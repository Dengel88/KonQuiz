"""Lock-free Single-Actor Match Engine pattern on Python asyncio.Queue.

Demonstrates how KonQuiz adjudicates real-time 3-player trivia battles without
a single `asyncio.Lock`: all player actions, bot moves, and token-tagged phase
timeouts flow sequentially through one `inbox` queue.
"""

from __future__ import annotations

import asyncio
import time
from dataclasses import dataclass, field
from typing import Any

# Synthetic demo questions (the live 830+ tournament question bank is private)
DEMO_QUESTIONS = [
    {"id": 1, "text": "Speed of light in vacuum (km/s, rounded)?", "correct": 300000},
    {"id": 2, "text": "Year the printing press was introduced by Gutenberg?", "correct": 1450},
]


@dataclass
class DemoMatchActor:
    match_id: str
    phase: int = 0
    answers: dict[int, tuple[float, float]] = field(default_factory=dict)
    inbox: asyncio.Queue[tuple[Any, ...]] = field(default_factory=asyncio.Queue)
    _timer_token: int = 0
    _timer_task: asyncio.Task[None] | None = None

    def submit(self, player_id: int, value: float) -> None:
        # Server arrival timestamp breaks ties deterministically
        self.inbox.put_nowait(("answer", player_id, value, time.monotonic()))

    def set_timer(self, seconds: float) -> None:
        self.cancel_timer()
        token = self._timer_token

        async def _fire() -> None:
            await asyncio.sleep(seconds)
            self.inbox.put_nowait(("timeout", token))

        self._timer_task = asyncio.create_task(_fire())

    def cancel_timer(self) -> None:
        # Incrementing token invalidates even an already-enqueued stale timeout
        self._timer_token += 1
        if self._timer_task:
            self._timer_task.cancel()
            self._timer_task = None

    async def run_round(self, q: dict[str, Any], participants: tuple[int, ...], duration: float = 0.25) -> list[int]:
        self.phase += 1
        self.answers.clear()
        self.set_timer(duration)
        while True:
            msg = await self.inbox.get()
            if msg[0] == "answer":
                _, pid, val, ts = msg
                if pid in participants and pid not in self.answers:
                    self.answers[pid] = (val, ts)
                if all(p in self.answers for p in participants):
                    break
            elif msg[0] == "timeout" and msg[1] == self._timer_token:
                break
        self.cancel_timer()
        target = q["correct"]
        ranked = sorted(
            self.answers.items(),
            key=lambda kv: (abs(kv[1][0] - target), kv[1][1]),
        )
        return [pid for pid, _ in ranked]


async def _demo() -> None:
    actor = DemoMatchActor(match_id="demo-001")
    task = asyncio.create_task(actor.run_round(DEMO_QUESTIONS[1], (101, 102, 103)))
    await asyncio.sleep(0.02)
    actor.submit(101, 1455)
    actor.submit(102, 1450)
    actor.submit(103, 1450)
    ranking = await task
    print("Deterministic round ranking (closest, then earliest):", ranking)


if __name__ == "__main__":
    asyncio.run(_demo())

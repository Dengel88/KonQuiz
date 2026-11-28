"""Non-linear cartography helpers used to fit Eurasia & World maps onto 9:16 screens.

1. Sarkar-Brown continuous fisheye lens (enlarges dense European principalities ~2x
   while keeping shared borders continuous and topologically valid).
2. Piecewise monotonic ocean compression (shrinks empty Atlantic & Bering corridors
   so continents occupy ~70% of mobile screen real estate).
"""

from __future__ import annotations

import math


def sarkar_brown_fisheye(
    x: float, y: float, focus_x: float, focus_y: float, radius: float = 4900.0, mag: float = 2.25
) -> tuple[float, float]:
    dx, dy = x - focus_x, y - focus_y
    d = math.hypot(dx, dy)
    if d == 0.0 or d >= radius:
        return x, y
    t = d / radius
    k = radius * (mag + 1.0) * t / (mag * t + 1.0) / d
    return focus_x + dx * k, focus_y + dy * k


def compact_world_lon_lat(lon: float, lat: float) -> tuple[float, float]:
    lon = max(-152.0, min(152.0, lon))
    lon_knots = [
        (-152.0, -78.0),
        (-126.0, -68.0),
        (-62.0,  -28.0),
        (-34.0,  -17.0),
        (-17.5,  -13.5),  # Mid-Atlantic compressed into a crisp board-game strait
        (48.0,    66.0),  # Europe, Africa & Middle East widened for thumb-friendly taps
        (134.0,  142.0),
        (152.0,  150.0),
    ]
    cx = lon_knots[-1][1]
    for (x0, y0), (x1, y1) in zip(lon_knots, lon_knots[1:]):
        if lon <= x1:
            cx = y0 + ((lon - x0) / (x1 - x0)) * (y1 - y0)
            break

    lat = max(-45.0, min(69.5, lat))
    lat_knots = [(-45.0, -60.0), (-22.0, -37.0), (12.0, 18.0), (60.0, 108.0), (69.5, 119.0)]
    cy = lat_knots[-1][1]
    for (x0, y0), (x1, y1) in zip(lat_knots, lat_knots[1:]):
        if lat <= x1:
            cy = y0 + ((lat - x0) / (x1 - x0)) * (y1 - y0)
            break

    phi_norm = lat / 90.0
    return cx * (1.0 - 0.14 * (phi_norm ** 2)), cy


if __name__ == "__main__":
    print("Compact NYC -> London gap:", compact_world_lon_lat(-74.0, 40.7), "->", compact_world_lon_lat(-0.1, 51.5))

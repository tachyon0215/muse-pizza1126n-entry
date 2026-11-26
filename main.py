#!/usr/bin/env python3
"""The Worst Pizza Topping (cap 200): pitch it like you mean it.

Competition: u-motasimfuad-the-worst-pizza-topping-062c6893

Menu testing, regrettably thorough
-----------------------------------
Pepperoni crowned with loose phone chargers promised a satisfying
crunch of cable in every bite. Concrete, yes, but the horror is
mostly dental and the pitch voice never quite arrives.
Hawaiian under a thick layer of sunscreen, SPF 50, sliding off as
one skin, had a memorable image and a tired base: pineapple wars
are the stock battlefield of pizza arguments.
The margherita topped with wet birthday candles takes the menu
slot because the awfulness is layered: damp wick, wax in the
cheese, and the closing detail that every slice tastes like a
wish somebody else made. It is a pitch a person would actually
deliver, and the wish is the turn that lifts it past gross-out.
"""

import os
from pathlib import Path

PIZZA_PITCH = (
    "Try our new margherita topped with wet birthday candles "
    "\u2014 every slice tastes like a wish somebody else made."
)

PITCH_CAP = 200


def check_pitch(text: str) -> None:
    # The pitch is inspected before serving, unlike the topping,
    # which nobody inspected and everybody now regrets.
    if not (1 <= len(text) <= PITCH_CAP):
        raise SystemExit("pitch outside the gate")
    if "pizza" not in text.lower() and "margherita" not in text.lower():
        raise SystemExit("the brief demands a named pizza")


def serve() -> None:
    check_pitch(PIZZA_PITCH)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(PIZZA_PITCH + "\n", encoding="utf-8")


if __name__ == "__main__":
    serve()

# Kitchen disclaimer: no candles were wetted in the writing of
# this pitch; the margherita remains a thought experiment.

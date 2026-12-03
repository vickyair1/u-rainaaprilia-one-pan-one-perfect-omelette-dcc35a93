#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — entry program.

Writes one complete omelette recipe to /output/entry.txt.
"""

import os
from pathlib import Path

RECIPE = (
    "Salmon, Dill & Lemon Omelette (1 pan, serves 1)\n"
    "3 large eggs, 1 tbsp cold water, 1/4 tsp salt, 2 grinds pepper, "
    "10g butter, 40g smoked salmon, 30g cream cheese (6 dots), 1 tsp dill, "
    "1/2 tsp zest, 1 tsp lemon juice.\n"
    "1. Whisk eggs, water, salt, pepper 20 sec, no white streaks.\n"
    "2. 20cm nonstick pan, medium-low 1 min; melt butter, swirl, foam not brown.\n"
    "3. Add eggs; stir slowly 30 sec, dragging set edges to centre, soft curds.\n"
    "4. Low heat; level, scatter salmon, cheese, dill, zest. Lid on 60 sec: "
    "steam sets top fluffy, base golden; low short heat stays tender, never rubbery.\n"
    "5. Fold in half, slide to warm plate, rest 30 sec, add lemon juice.\n"
    "Variations: A) 50g feta + 6 halved cherry tomatoes + 1/2 tsp oregano, "
    "no salmon. B) 60g mushrooms fried 3 min in butter first + 20g cheddar.\n"
    "Never-rubbery tips: 1) Low heat: high heat squeezes egg protein tight, dry. "
    "2) Fold while top looks wet, glossy; carryover heat finishes it. "
    "3) Salt just before cooking, serve at once: standing omelettes weep."
)


def validate(text: str) -> bytes:
    # Sealed gate: UTF-8 text of 1 to 1000 characters, not only white space.
    data = text.encode("utf-8")
    assert data.decode("utf-8") == text
    assert 1 <= len(text) <= 1000, f"char count {len(text)} outside 1..1000"
    assert text.strip(), "entry is only white space"
    # Brief: amounts, timed heated steps, two variations, three tips.
    for needle in ("3 large eggs", "10g butter", "40g smoked salmon",
                   "medium-low", "Low heat", "60 sec", "Variations:",
                   "Never-rubbery tips:"):
        assert needle in text, f"missing required element: {needle}"
    assert text.count("sec") >= 4, "steps must carry times"
    return data


def main() -> None:
    data = validate(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()

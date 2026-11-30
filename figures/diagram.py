from textwrap import wrap

subtitle = "Exact uniform graph sampling"
title = "Deletion witnesses give equal accepted mass"
formula = "Four witnesses versus three"
alt = (
    "The upper graph has four isolated vertices, all valid single deletions. "
    "The lower graph has a path 1–2–3 and isolated vertex 4. Only deletions "
    "1, 2 and 3 are valid. Orange marks the invalid deletion."
)
notes = wrap(
    "Upper: the edgeless graph has four valid singleton deletions. Lower: the path "
    "1–2–3 survives if vertex 4 is deleted, so only the other three deletions "
    "are valid. The acceptance multipliers are 1/4 and 1/3 respectively. "
    "Each graph therefore gets one marked pair's worth of accepted mass.", 49,
)
lines, dots, labels = [], [], []
upper = [(-.95,-.65,.85), (.05,-.65,.85), (1.05,-.65,.85), (.45,.65,.85)]
lower = [(-.95,-.65,-.9), (.05,-.65,-.9), (1.05,-.65,-.9), (.45,.65,-.9)]
for i, (a,b) in enumerate(zip(upper, lower), 1):
    lines.append(("grid", [a,b]))
    dots.extend([("open", a), ("open" if i < 4 else "focus", b)])
    labels.extend([(str(i), a, 6, -16), (str(i), b, 6, 3)])
lines.append(("curve", lower[:3]))
labels.extend([("Edgeless", (-1.13,.45,.85), -35,-24), ("Path and isolate", (-1.22,.38,-.9), -28,12)])

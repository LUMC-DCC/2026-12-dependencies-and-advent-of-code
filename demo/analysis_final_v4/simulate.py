"""Simulate daily step counts for a small cohort and plot the weekly means.
Usage: python simulate.py
"""
import matplotlib

matplotlib.use("Agg")  # write a PNG instead of opening a window

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

rng = np.random.default_rng(seed=2026)

rows = pd.DataFrame(columns=["participant", "day", "steps"])
for participant in range(1, 6):
    for day in range(1, 29):
        steps = int(rng.normal(loc=6000 + 400 * participant, scale=1500))
        # Written in 2022, when this was the normal way to add a row.
        rows = rows.append(
            {"participant": participant, "day": day, "steps": steps},
            ignore_index=True,
        )

rows["week"] = (rows["day"] - 1) // 7 + 1
weekly = rows.groupby(["participant", "week"])["steps"].mean().unstack("participant")

ax = weekly.plot(marker="o", title="Mean daily steps per week (simulated)")
ax.set_xlabel("week")
ax.set_ylabel("steps")
plt.savefig("weekly_steps.png", dpi=150, bbox_inches="tight")
print(weekly.round(0))

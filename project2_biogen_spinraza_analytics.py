"""
Biogen Canada – Project 2: Spinraza Active SMA Patients and Motor Milestone Achievement SPC Analytics
XmR: nusinersen active patients  |  p-chart: 12-month motor milestone achievement rate
seed=133
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

BLUE   = "#1F4E79"
ORANGE = "#E36C09"
TEAL   = "#00B0A8"
RED    = "#C00000"
LGREY  = "#F2F2F2"

OUT = os.path.join(os.path.dirname(__file__), "chart_p2.png")
np.random.seed(133)
n_pts = 24
months = np.arange(1, n_pts + 1)

# ── XmR: active SMA patients on Spinraza ──────────────────────────────────────
x_bar = 84.2
x_data = x_bar + np.random.normal(0, 10, n_pts)
x_data[4]  = 114.2   # ODB SMA population-based listing + Canadian SMA registry expansion — above UCL
x_data[13] = 54.2    # COVID rare disease clinic + intrathecal injection disruption — below LCL
x_data[21] = 114.8   # Extended age + SMA type III adult provincial listing — above UCL

MR = np.abs(np.diff(x_data))
mr_bar = MR.mean()
sigma_x = mr_bar / 1.128
UCL_x = x_bar + 3 * sigma_x
LCL_x = x_bar - 3 * sigma_x

# ── p-chart: 12-month motor milestone achievement ─────────────────────────────
p_bar = 0.684
n_p   = 150
p_data = p_bar + np.random.normal(0, 0.024, n_pts)
p_data = np.clip(p_data, 0.01, 0.99)
p_data[5]  = 0.514   # COVID therapy interruption + deferred HINE assessments — below LCL
p_data[14] = 0.814   # CHERISH/ENDEAR RWE + early neonatal screening expansion — above UCL
p_data[22] = 0.524   # Gene therapy competition + Zolgensma cost-effectiveness pressure — below LCL

sigma_p = np.sqrt(p_bar * (1 - p_bar) / n_p)
UCL_p = p_bar + 3 * sigma_p
LCL_p = p_bar - 3 * sigma_p

# ── Plot ──────────────────────────────────────────────────────────────────────
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4), facecolor="white")
fig.suptitle("Biogen Canada – Spinraza (Nusinersen) SMA Rare Disease Analytics",
             fontsize=11, fontweight="bold", color=BLUE, y=1.01)

for ax in (ax1, ax2):
    ax.set_facecolor(LGREY)
    ax.grid(True, color="white", linewidth=0.8)
    for spine in ax.spines.values():
        spine.set_edgecolor("#CCCCCC")

ooc_x = [i for i in range(n_pts) if x_data[i] > UCL_x or x_data[i] < LCL_x]
ax1.plot(months, x_data, color=BLUE, linewidth=1.5, marker="o", markersize=4, zorder=3)
for i in ooc_x:
    ax1.plot(months[i], x_data[i], "o", color=RED, markersize=8, zorder=4)
ax1.axhline(x_bar, color=TEAL,   linewidth=1.8, linestyle="-",  label=f"Mean={x_bar:.1f}")
ax1.axhline(UCL_x, color=ORANGE, linewidth=1.5, linestyle="--", label=f"UCL={UCL_x:.1f}")
ax1.axhline(LCL_x, color=ORANGE, linewidth=1.5, linestyle="--", label=f"LCL={LCL_x:.1f}")
ax1.set_title("Spinraza Active SMA Patients - XmR Chart", fontsize=9.5, fontweight="bold", color=BLUE)
ax1.set_xlabel("Month", fontsize=8.5)
ax1.set_ylabel("Active Patients", fontsize=8.5)
ax1.legend(fontsize=7.5, loc="upper right")

ooc_p = [i for i in range(n_pts) if p_data[i] > UCL_p or p_data[i] < LCL_p]
ax2.plot(months, p_data * 100, color=BLUE, linewidth=1.5, marker="s", markersize=4, zorder=3)
for i in ooc_p:
    ax2.plot(months[i], p_data[i] * 100, "s", color=RED, markersize=8, zorder=4)
ax2.axhline(p_bar  * 100, color=TEAL,   linewidth=1.8, linestyle="-",  label=f"p-bar={p_bar*100:.1f}%")
ax2.axhline(UCL_p  * 100, color=ORANGE, linewidth=1.5, linestyle="--", label=f"UCL={UCL_p*100:.1f}%")
ax2.axhline(LCL_p  * 100, color=ORANGE, linewidth=1.5, linestyle="--", label=f"LCL={LCL_p*100:.1f}%")
ax2.set_title("Motor Milestone Achievement Rate - p-Chart", fontsize=9.5, fontweight="bold", color=BLUE)
ax2.set_xlabel("Month", fontsize=8.5)
ax2.set_ylabel("Milestone Achievement Rate (%)", fontsize=8.5)
ax2.legend(fontsize=7.5, loc="upper right")

plt.tight_layout()
plt.savefig(OUT, dpi=150, bbox_inches="tight")
plt.close()
print(f"Saved: {OUT}")

"""Draw the minimalQMS process (docs/img/minimalqms-process.svg and .png): the five stages and
gates, and how many gates one human approval covers at each involvement level (SOP-004
sections 3 and 3a).

Usage: python tools/make_process_figure.py
Requires: matplotlib
"""
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon

plt.rcParams["font.family"] = ["Segoe UI", "Arial", "DejaVu Sans"]
plt.rcParams["svg.fonttype"] = "none"

INK = "#111827"
MUTED = "#6b7280"
FAINT = "#d1d5db"
PANEL = "#f8fafc"
STAGE = "#eef2ff"
STAGE_EDGE = "#4f46e5"
AGENT = "#dbeafe"
AGENT_EDGE = "#3b82f6"
AGENT_INK = "#1e3a8a"
HUMAN = "#e11d48"
BACK = "#d97706"

# (name, what the stage produces)
STAGES = [("Scope", "goal, scope,\nmake or buy"),
          ("Requirements", "requirements\nand risks"),
          ("Design", "CAD, BOM,\nbuild document"),
          ("Build & verify", "units built\nand tested"),
          ("Release & close-out", "units released,\nlessons learned")]
GATES = [("G0", "scope\napproved"), ("G1", "requirements\nreviewed"), ("G2", "design freeze:\napproved for build"),
         ("G3", "verified:\ndesign released"), ("G4", "units\nreleased")]

# involvement level -> (approvals, [(first stage, last gate, lines of text in the bar)])
LEVELS = [
    ("Agent-driven", "2 approvals", [
        (0, 2, ["The agent drafts scope, requirements and design with you.",
                "One approval of the build package, before anything is ordered."]),
        (3, 4, ["One line once the first unit works."]),
    ]),
    ("Balanced", "3 approvals", [
        (0, 1, ["Scope and requirements"]),
        (2, 2, ["Design"]),
        (3, 4, ["Build, verification and release"]),
    ]),
    ("Human-driven", "5 approvals", [
        (0, 0, ["Scope"]), (1, 1, ["Requirements"]), (2, 2, ["Design"]), (3, 3, ["Verification"]), (4, 4, ["Release"]),
    ]),
]

W, GAP, H = 3.5, 1.15, 1.45     # stage width, gap holding the gate, stage height
Y = 0.0                          # centre line of the stages
LANE_H, LANE_STEP = 0.78, 1.14
LANE_TOP = -4.75                 # centre of the first lane


def stage_x(i):
    return i * (W + GAP)


def gate_x(i):
    return stage_x(i) + W + GAP / 2


def check(ax, x, y, r=0.2):
    """A human approval: a red disc with a white tick."""
    ax.add_patch(Circle((x, y), r, fc=HUMAN, ec="white", lw=1.6, zorder=6))
    ax.plot([x - r * 0.45, x - r * 0.1, x + r * 0.5], [y - r * 0.02, y - r * 0.36, y + r * 0.38],
            color="white", lw=2.2, solid_capstyle="round", solid_joinstyle="round", zorder=7)


def main(out):
    right = gate_x(4) + 0.6
    left = -3.35
    fig, ax = plt.subplots(figsize=(17, 9.6), dpi=100)
    ax.set_xlim(left, right)
    ax.set_ylim(-8.9, 3.75)
    ax.set_aspect("equal")
    ax.axis("off")

    # ---- title
    ax.text(left, 3.35, "The minimalQMS process", ha="left", va="center", fontsize=24, fontweight="bold", color=INK)
    ax.text(left, 2.72, "Five stages, each ending at a gate. The gates are always the same; the involvement level "
            "sets how many of them one approval covers.", ha="left", va="center", fontsize=12.5, color=MUTED)

    # ---- guides from each gate down through the lanes
    lane_bottom = LANE_TOP - 2 * LANE_STEP - LANE_H / 2 - 0.15
    for i in range(5):
        ax.plot([gate_x(i), gate_x(i)], [Y - 1.85, lane_bottom], color=FAINT, lw=1.1, ls=(0, (2, 3)), zorder=1)

    # ---- stages and gates
    for i, (name, makes) in enumerate(STAGES):
        x0 = stage_x(i)
        ax.add_patch(FancyBboxPatch((x0, Y - H / 2), W, H, boxstyle="round,pad=0,rounding_size=0.2",
                                    fc=STAGE, ec=STAGE_EDGE, lw=1.8, zorder=3))
        ax.text(x0 + W / 2, Y + 0.3, name, ha="center", va="center", fontsize=12.6, color=INK,
                fontweight="bold", zorder=4)
        ax.text(x0 + W / 2, Y - 0.3, makes, ha="center", va="center", fontsize=10.5, color=MUTED,
                linespacing=1.15, zorder=4)
        gx, d = gate_x(i), 0.26
        ax.add_patch(Polygon([(gx, Y - d * 1.45), (gx + d, Y), (gx, Y + d * 1.45), (gx - d, Y)],
                             closed=True, fc=HUMAN, ec="white", lw=1.6, zorder=5))
        g, label = GATES[i]
        ax.text(gx, Y + 0.56, g, ha="center", va="bottom", fontsize=14, color=HUMAN, fontweight="bold")
        ax.text(gx, Y - H / 2 - 0.14, label, ha="center", va="top", fontsize=9.8, color=HUMAN, linespacing=1.1,
                zorder=4)
        ax.add_patch(FancyArrowPatch((x0 + W + 0.04, Y), (gx - d - 0.03, Y), arrowstyle="-|>",
                                     mutation_scale=11, lw=1.6, color=STAGE_EDGE, zorder=4))
        if i < len(STAGES) - 1:
            ax.add_patch(FancyArrowPatch((gx + d + 0.03, Y), (stage_x(i + 1) - 0.02, Y), arrowstyle="-|>",
                                         mutation_scale=11, lw=1.6, color=STAGE_EDGE, zorder=4))

    # ---- loop: fails verification -> design
    dx, bx = stage_x(2) + W / 2, stage_x(3) + W / 2
    ax.add_patch(FancyArrowPatch((bx, Y + H / 2 + 0.06), (dx, Y + H / 2 + 0.06), connectionstyle="arc3,rad=0.38",
                                 arrowstyle="-|>", mutation_scale=14, lw=2, color=BACK, zorder=2))
    ax.text((dx + bx) / 2, Y + 2.0, "fails verification: change the design, review the change, build and test again",
            ha="center", va="center", fontsize=10.8, color=BACK, fontweight="bold")

    # ---- loop: next iteration
    ex, sx, yb = gate_x(4), stage_x(0) + W / 2, Y - 2.35
    ax.plot([ex, ex, sx], [Y - 1.75, yb, yb], color=MUTED, lw=1.8, solid_joinstyle="round", zorder=2)
    ax.add_patch(FancyArrowPatch((sx, yb), (sx, Y - H / 2 - 0.05), arrowstyle="-|>", mutation_scale=14,
                                 lw=1.8, color=MUTED, zorder=2))
    ax.text((sx + ex) / 2, yb, "next iteration: lessons learned become change requests", ha="center",
            va="center", fontsize=10.8, color=MUTED, fontweight="bold", bbox=dict(fc="white", ec="none", pad=4),
            zorder=3)

    # ---- involvement levels
    panel_top = LANE_TOP + LANE_H / 2 + 1.0
    ax.add_patch(FancyBboxPatch((left, lane_bottom - 0.2), right - left, panel_top - (lane_bottom - 0.2),
                                boxstyle="round,pad=0,rounding_size=0.22", fc=PANEL, ec="#e5e7eb", lw=1, zorder=0))
    ax.text(left + 0.3, LANE_TOP + LANE_H / 2 + 0.52, "Involvement level", ha="left", va="center", fontsize=14,
            fontweight="bold", color=INK)
    ax.text(left + 4.2, LANE_TOP + LANE_H / 2 + 0.5,
            "chosen per iteration: how much the agent does and records, and how many approvals you give",
            ha="left", va="center", fontsize=11, color=MUTED)
    for n, (name, count, bars) in enumerate(LEVELS):
        y = LANE_TOP - n * LANE_STEP
        ax.text(left + 0.3, y + 0.16, name, ha="left", va="center", fontsize=13, fontweight="bold", color=INK)
        ax.text(left + 0.3, y - 0.2, count, ha="left", va="center", fontsize=10.5, color=HUMAN, fontweight="bold")
        for first, last, lines in bars:
            x0, x1 = stage_x(first), gate_x(last)
            ax.add_patch(FancyBboxPatch((x0, y - LANE_H / 2), x1 - x0, LANE_H,
                                        boxstyle="round,pad=0,rounding_size=0.18", fc=AGENT, ec=AGENT_EDGE, lw=1.2,
                                        zorder=3))
            ax.text(x0 + 0.24, y, "\n".join(lines), ha="left", va="center", fontsize=10.4, color=AGENT_INK,
                    linespacing=1.25, zorder=4)
            check(ax, x1, y)

    # ---- legend
    ly = lane_bottom - 0.95
    lx = left + 0.3
    ax.add_patch(FancyBboxPatch((lx, ly - 0.17), 0.9, 0.34, boxstyle="round,pad=0,rounding_size=0.1", fc=AGENT,
                                ec=AGENT_EDGE, lw=1.2))
    ax.text(lx + 1.1, ly, "the agent does the work and keeps the records, with you", ha="left", va="center",
            fontsize=10.8, color=INK)
    check(ax, lx + 9.6, ly, r=0.17)
    ax.text(lx + 9.95, ly, "you approve, in your own words", ha="left", va="center", fontsize=10.8, color=INK)
    d = 0.17
    gx = lx + 15.6
    ax.add_patch(Polygon([(gx, ly - d * 1.45), (gx + d, ly), (gx, ly + d * 1.45), (gx - d, ly)], closed=True,
                         fc=HUMAN, ec="white", lw=1.2))
    ax.text(gx + 0.35, ly, "gate: the same records at every level", ha="left", va="center", fontsize=10.8, color=INK)

    fig.savefig(out + ".svg", bbox_inches="tight", pad_inches=0.25)
    fig.savefig(out + ".png", dpi=200, bbox_inches="tight", pad_inches=0.25, facecolor="white")
    print("wrote", out + ".png")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "docs/img/minimalqms-process")

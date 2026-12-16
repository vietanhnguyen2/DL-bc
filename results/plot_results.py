#!/usr/bin/env python3
"""Plot every figure used in Section 5 of main.tex from results/raw/.

Reuses collect() from aggregate_results.py, so figures and tables share one source.
Needs matplotlib:  uv run --no-project --with matplotlib python results/plot_results.py
Writes results/figures/<name>.pdf (for LaTeX) and <name>.png (preview).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from aggregate_results import ARCH_LABEL, ARCH_ORDER, RAW, SOICT_CLASSES, UA_CLASSES, collect  # noqa: E402

OUT = ROOT / "figures"
# One fixed colour per detector (validated categorical slots 1-5, adjacent order = ARCH_ORDER).
COLOR = {"faster_rcnn": "#257de0", "detr": "#f47230", "fcos": "#00b894", "retinanet": "#f2a600", "yolo26m": "#ee7fac"}
TEXT, TEXT2, GRID, NEUTRAL = "#191919", "#666666", "#e5e5e5", "#257de0"

plt.rcParams.update({
    "font.size": 8, "axes.titlesize": 9, "axes.labelsize": 8, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
    "legend.fontsize": 7.5, "axes.edgecolor": GRID, "axes.linewidth": 0.8, "axes.labelcolor": TEXT2,
    "xtick.color": TEXT2, "ytick.color": TEXT2, "text.color": TEXT, "axes.titlecolor": TEXT,
    "axes.spines.top": False, "axes.spines.right": False, "savefig.bbox": "tight", "savefig.dpi": 200,
    "pdf.fonttype": 42,
})


def style(ax, grid_axis="y"):
    ax.grid(axis=grid_axis, color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)


def save(fig, name):
    OUT.mkdir(exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"{name}.{ext}")
    plt.close(fig)
    print("wrote", f"figures/{name}.pdf")


def grouped_bars(ax, groups, rows, value_fn):
    """groups: x categories; rows: runs (one bar each per group, fixed colour per detector)."""
    n = len(rows)
    width = min(0.8 / n, 0.16)
    for i, r in enumerate(rows):
        xs = [g + (i - (n - 1) / 2) * (width + 0.012) for g in range(len(groups))]
        ax.bar(xs, [value_fn(r, g) for g in groups], width=width, color=COLOR[r["arch"]],
               label=ARCH_LABEL[r["arch"]], linewidth=0)
    ax.set_xticks(range(len(groups)))


def legend_top(fig, rows, ncol=None):
    handles = [plt.Rectangle((0, 0), 1, 1, color=COLOR[r["arch"]]) for r in rows]
    fig.legend(handles, [ARCH_LABEL[r["arch"]] for r in rows], loc="upper center", ncol=ncol or len(rows),
               frameon=False, bbox_to_anchor=(0.5, 1.04), handlelength=1.0, columnspacing=1.2)


def per_class(rows, classes, name, title):
    fig, ax = plt.subplots(figsize=(6.3, 2.4))
    groups = ["all"] + classes
    grouped_bars(ax, groups, rows, lambda r, g: r["metrics"]["map"] if g == "all" else r["metrics"]["per_class"][g]["ap"])
    ax.set_xticklabels(["All classes"] + classes)
    ax.set_ylabel("AP@[.5:.95]")
    ax.set_ylim(0, 0.8)
    ax.set_title(title, loc="left")
    style(ax)
    legend_top(fig, rows)
    save(fig, name)


def subgroups(ua):
    panels = [("size_coco", ["small", "medium", "large"], "Object size (COCO area thresholds)"),
              ("occlusion_level", ["none", "partial", "heavy"], "Occlusion level")]
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.5), sharey=True)
    for ax, (fam, names, title) in zip(axes, panels):
        grouped_bars(ax, names, ua, lambda r, g, fam=fam: r["metrics"]["subgroups"][fam][g]["map"])
        n_gt = [ua[0]["metrics"]["subgroups"][fam][g]["num_gt"] for g in names]
        ax.set_xticklabels([f"{g}\n(n={n:,})" for g, n in zip(names, n_gt)])
        ax.set_title(title, loc="left")
        style(ax)
    axes[0].set_ylabel("AP@[.5:.95]")
    axes[0].set_ylim(0, 0.6)
    legend_top(fig, ua)
    fig.text(0.0, -0.06, "UA-DETRAC test (5,625 frames). n = ground-truth boxes in the group.", color=TEXT2, fontsize=7)
    save(fig, "f53_ua_detrac_subgroups")


def leakage(v1, cs):
    archs = [a for a in ARCH_ORDER if a in v1 and a in cs]
    metrics = [("map", "AP@[.5:.95]"), ("map_50", "AP@0.5"), ("map_small", "AP small")]
    fig, axes = plt.subplots(1, 3, figsize=(6.3, 2.0), sharey=True, gridspec_kw={"wspace": 0.12})
    c_v1, c_cam = "#257de0", "#f47230"
    for ax, (k, title) in zip(axes, metrics):
        for y, a in enumerate(archs):
            x1, x2 = v1[a]["metrics"][k], cs[a]["metrics"][k]
            ax.plot([x2, x1], [y, y], color=GRID, linewidth=2, solid_capstyle="round", zorder=1)
            ax.scatter([x1], [y], s=36, color=c_v1, edgecolor="white", linewidth=1.5, zorder=3)
            ax.scatter([x2], [y], s=36, color=c_cam, edgecolor="white", linewidth=1.5, zorder=3)
            ax.annotate(f"{x2 - x1:+.3f}", ((x1 + x2) / 2, y), xytext=(0, 5), textcoords="offset points",
                        ha="center", fontsize=6.5, color=TEXT2)
        ax.set_title(title, loc="left")
        vals = [m[a]["metrics"][k] for a in archs for m in (v1, cs)]
        pad = 0.25 * (max(vals) - min(vals))
        ax.set_xlim(min(vals) - pad, max(vals) + pad)
        style(ax, "x")
    axes[0].set_yticks(range(len(archs)))
    axes[0].set_yticklabels([ARCH_LABEL[a] for a in archs])
    axes[0].set_ylim(-0.6, len(archs) - 0.4)
    axes[0].invert_yaxis()
    handles = [Line2D([], [], marker="o", linestyle="", markersize=6, color=c, markeredgecolor="white") for c in (c_v1, c_cam)]
    fig.legend(handles, ["Original Roboflow split (681 test images)", "Camera-disjoint split (1,000 test images)"],
               loc="upper center", ncol=2, frameon=False, bbox_to_anchor=(0.5, 1.1))
    save(fig, "f542_soict_leakage")


def accuracy_latency(rows):
    """One colour, direct labels: identity comes from the label (5 series exceed the all-pairs cap)."""
    t4 = [r for r in rows if r.get("hardware", {}).get("gpu_name", "").endswith("T4")]
    panels = [("ua_detrac", "UA-DETRAC (540x960)"), ("soict_v1", "SoICT original split (720x1280)")]
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.6))
    for ax, (g, title) in zip(axes, panels):
        rs = [r for r in t4 if r["group"] == g]
        # Label placement per point (offset in points, alignment) so close points do not collide.
        place = {
            ("ua_detrac", "fcos"): ((0, 7), "center", "bottom"),
            ("ua_detrac", "faster_rcnn"): ((-7, 0), "right", "center"),
            ("ua_detrac", "retinanet"): ((0, -7), "center", "top"),
            ("soict_v1", "faster_rcnn"): ((0, -7), "center", "top"),
            ("soict_v1", "retinanet"): ((0, 7), "center", "bottom"),
            ("soict_v1", "fcos"): ((0, 7), "center", "bottom"),
        }
        for r in rs:
            x, y = r["timing"]["latency_mean_ms"], r["metrics"]["map"]
            p50, p99 = r["timing"]["latency_p50_ms"], r["timing"]["latency_p99_ms"]
            ax.plot([p50, p99], [y, y], color=NEUTRAL, alpha=0.35, linewidth=2, solid_capstyle="round")
            ax.scatter([x], [y], s=40, color=NEUTRAL, edgecolor="white", linewidth=1.5, zorder=3)
            off, ha, va = place.get((g, r["arch"]), ((7, 0), "left", "center"))
            ax.annotate(f"{ARCH_LABEL[r['arch']]} ({r['timing']['fps_mean']:.1f} FPS)", (x, y), xytext=off,
                        textcoords="offset points", fontsize=7, ha=ha, va=va, color=TEXT)
        xmax = max(r["timing"]["latency_p99_ms"] for r in rs)
        ax.set_xlim(0, xmax * 1.35)
        ys = [r["metrics"]["map"] for r in rs]
        ax.set_ylim(min(ys) - 0.02, max(ys) + 0.02)
        ax.axvline(40, color=TEXT2, linewidth=1, linestyle=(0, (6, 4)))
        ax.annotate("25 FPS", (40, ax.get_ylim()[1]), xytext=(3, -8), textcoords="offset points", fontsize=6.5, color=TEXT2)
        ax.set_title(title, loc="left")
        style(ax, "both")
    fig.supxlabel("Latency per image, ms (dot = mean, bar = p50 to p99)", fontsize=8, color=TEXT2, y=-0.04)
    axes[0].set_ylabel("AP@[.5:.95] (test)")
    fig.text(0.0, -0.12, "Tesla T4, batch 1, fp32. DETR is not shown: its speed was measured on a different GPU (RTX PRO 6000).",
             color=TEXT2, fontsize=7)
    save(fig, "f55_accuracy_latency")


def latency_distribution(rows):
    rs = [r for r in rows if r["group"] == "ua_detrac" and r.get("hardware", {}).get("gpu_name", "").endswith("T4")]
    data = []
    for r in rs:
        b = json.loads((ROOT / r["source"]).read_text())
        data.append(b["latencies_ms"])
    fig, ax = plt.subplots(figsize=(6.3, 1.9))
    bp = ax.boxplot(data, orientation="horizontal", widths=0.45, whis=(1, 99), showfliers=False, patch_artist=True,
                    medianprops={"color": "white", "linewidth": 1.5})
    for patch in bp["boxes"]:
        patch.set(facecolor=NEUTRAL, linewidth=0)
    for part in ("whiskers", "caps"):
        for line in bp[part]:
            line.set(color=NEUTRAL, linewidth=1)
    ax.set_yticks(range(1, len(rs) + 1))
    ax.set_yticklabels([ARCH_LABEL[r["arch"]] for r in rs])
    ax.invert_yaxis()
    ax.set_xlim(0, None)
    ax.set_xlabel("Latency per image, ms (box = p25 to p75, whiskers = p1 to p99)")
    ax.set_title("Per-image latency on UA-DETRAC test, Tesla T4, batch 1", loc="left")
    style(ax, "x")
    save(fig, "f55_latency_distribution")


def val_curves():
    fig, ax = plt.subplots(figsize=(6.3, 2.2))
    runs = []
    for d in sorted((RAW / "soict_camsplit").iterdir()):
        summ = json.loads((d / "run_summary.json").read_text())
        pts = [json.loads(l) for l in (d / "training_history.jsonl").read_text().splitlines() if l.strip()]
        pts = [(p["global_step"], p["metrics"]["map"]) for p in pts if p.get("event") != "train" and "map" in p.get("metrics", {})]
        runs.append((summ["architecture"], pts))
    runs.sort(key=lambda t: ARCH_ORDER.index(t[0]))
    for arch, pts in runs:
        xs, ys = zip(*pts)
        ax.plot(xs, ys, color=COLOR[arch], linewidth=2, solid_capstyle="round", label=ARCH_LABEL[arch])
        ax.scatter(xs, ys, s=14, color=COLOR[arch], edgecolor="white", linewidth=1, zorder=3)
    ax.set_xlabel("Training iteration")
    ax.set_ylabel("Validation AP@[.5:.95]")
    ax.set_title("SoICT camera-disjoint split: validation AP at each checkpoint (one seed)", loc="left")
    style(ax, "y")
    ax.legend(frameon=False, ncol=4, loc="lower right")
    save(fig, "f_appendix_soict_camsplit_val_curves")


def main():
    rows = collect()
    by = lambda g: [r for r in rows if r["group"] == g]
    per_class(by("ua_detrac"), UA_CLASSES, "f52_ua_detrac_per_class", "UA-DETRAC test: AP per class")
    subgroups(by("ua_detrac"))
    per_class(by("soict_v1"), SOICT_CLASSES, "f54_soict_v1_per_class", "SoICT original split: AP per class")
    per_class(by("soict_camsplit"), SOICT_CLASSES, "f54_soict_camsplit_per_class", "SoICT camera-disjoint split: AP per class")
    leakage({r["arch"]: r for r in by("soict_v1")}, {r["arch"]: r for r in by("soict_camsplit")})
    accuracy_latency(rows)
    latency_distribution(rows)
    val_curves()


if __name__ == "__main__":
    main()

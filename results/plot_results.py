#!/usr/bin/env python3
"""Plot every figure used in Section 5 of main.tex from results/raw/.

Reuses collect() from aggregate_results.py, so figures and tables share one source.
Needs matplotlib:  uv run --no-project --with matplotlib python results/plot_results.py
Writes results/figures/<name>.pdf (for LaTeX) and <name>.png (preview), plus
figures/figures.tex with a ready-to-input figure environment and caption for each.
Figures carry no overall title: the LaTeX caption is the title, and notes live there too.
"""
from __future__ import annotations

import json
import math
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
TEXT, TEXT2, GRID, NEUTRAL, NEUTRAL_DARK = "#191919", "#666666", "#e5e5e5", "#257de0", "#0e3d7e"
WIDTH = 6.3  # inches, \textwidth of the report
AP_LABEL = "AP@[.50:.95]"
CAPTIONS: list[tuple[str, str, str]] = []  # (file, label, caption)

plt.rcParams.update({
    "font.size": 8, "axes.titlesize": 8.5, "axes.titleweight": "bold", "axes.titlepad": 6,
    "axes.labelsize": 8, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "legend.fontsize": 7.5,
    "axes.edgecolor": "#cccccc", "axes.linewidth": 0.8, "axes.labelcolor": TEXT2,
    "xtick.color": TEXT2, "ytick.color": TEXT2, "text.color": TEXT, "axes.titlecolor": TEXT,
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "savefig.dpi": 220, "pdf.fonttype": 42, "figure.constrained_layout.h_pad": 0.04,
    "figure.constrained_layout.w_pad": 0.04,
})


def new_fig(h, ncols=1, **kw):
    return plt.subplots(1, ncols, figsize=(WIDTH, h), layout="constrained", **kw)


def style(ax, grid_axis="y"):
    ax.grid(axis=grid_axis, color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, pad=4)
    if grid_axis == "x":
        ax.spines["bottom"].set_visible(False)


def nice_max(v, step=0.1):
    return math.ceil(v * 1.08 / step) * step


def legend_outside(fig, handles, labels, ncol=None):
    fig.legend(handles, labels, loc="outside upper center", ncol=ncol or len(labels), frameon=False,
               handlelength=1.0, handleheight=0.9, columnspacing=1.6, borderaxespad=0.2)


def model_legend(fig, archs):
    legend_outside(fig, [plt.Rectangle((0, 0), 1, 1, color=COLOR[a]) for a in archs], [ARCH_LABEL[a] for a in archs])


def save(fig, name, label, caption):
    OUT.mkdir(exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"{name}.{ext}")
    plt.close(fig)
    CAPTIONS.append((name, label, caption))
    print("wrote", f"figures/{name}.pdf")


def grouped_bars(ax, groups, rows, value_fn):
    n = len(rows)
    width = 0.8 / n - 0.02
    for i, r in enumerate(rows):
        xs = [g + (i - (n - 1) / 2) * (width + 0.02) for g in range(len(groups))]
        ax.bar(xs, [value_fn(r, g) for g in groups], width=width, color=COLOR[r["arch"]], linewidth=0)
    ax.set_xticks(range(len(groups)))
    ax.set_xlim(-0.55, len(groups) - 0.45)


def per_class(rows, classes, name, label, caption):
    fig, ax = new_fig(2.3)
    groups = ["all"] + classes
    grouped_bars(ax, groups, rows, lambda r, g: r["metrics"]["map"] if g == "all" else r["metrics"]["per_class"][g]["ap"])
    ax.set_xticklabels(["All classes"] + [c.capitalize() for c in classes])
    ax.get_xticklabels()[0].set_fontweight("bold")
    ax.axvline(0.5, color="#cccccc", linewidth=0.8)
    top = max(max(r["metrics"]["map"], *(r["metrics"]["per_class"][c]["ap"] for c in classes)) for r in rows)
    ax.set_ylim(0, nice_max(top))
    ax.set_ylabel(AP_LABEL)
    style(ax)
    model_legend(fig, [r["arch"] for r in rows])
    save(fig, name, label, caption)


def subgroups(ua):
    panels = [("size_coco", ["small", "medium", "large"], "Object size (COCO area)"),
              ("occlusion_level", ["none", "partial", "heavy"], "Occlusion level")]
    fig, axes = new_fig(2.4, ncols=2, sharey=True)
    for ax, (fam, names, title) in zip(axes, panels):
        grouped_bars(ax, names, ua, lambda r, g, fam=fam: r["metrics"]["subgroups"][fam][g]["map"])
        n_gt = [ua[0]["metrics"]["subgroups"][fam][g]["num_gt"] for g in names]
        ax.set_xticklabels([f"{g.capitalize()}\nn = {n:,}" for g, n in zip(names, n_gt)])
        ax.set_title(title, loc="left")
        style(ax)
    top = max(r["metrics"]["subgroups"][f][g]["map"] for r in ua for f, ns, _ in panels for g in ns)
    axes[0].set_ylim(0, nice_max(top))
    axes[0].set_ylabel(AP_LABEL)
    model_legend(fig, [r["arch"] for r in ua])
    save(fig, "f53_ua_detrac_subgroups", "fig:ua-subgroups",
         "AP on the UA-DETRAC test set (5\\,625 frames) by object size (COCO area thresholds) and occlusion level. "
         "$n$ is the number of ground-truth boxes in each group.")


def leakage(v1, cs):
    archs = [a for a in ARCH_ORDER if a in v1 and a in cs]
    metrics = [("map", AP_LABEL), ("map_50", "AP@0.50"), ("map_small", "AP small")]
    fig, axes = new_fig(2.1, ncols=3, sharey=True)
    c_v1, c_cam = "#257de0", "#f47230"
    for ax, (k, title) in zip(axes, metrics):
        for y, a in enumerate(archs):
            x1, x2 = v1[a]["metrics"][k], cs[a]["metrics"][k]
            ax.plot([x2, x1], [y, y], color="#d0d0d0", linewidth=2, solid_capstyle="round", zorder=1)
            ax.scatter([x1], [y], s=38, color=c_v1, edgecolor="white", linewidth=1.5, zorder=3)
            ax.scatter([x2], [y], s=38, color=c_cam, edgecolor="white", linewidth=1.5, zorder=3)
            ax.annotate(f"{x2 - x1:+.3f}", ((x1 + x2) / 2, y), xytext=(0, 5), textcoords="offset points",
                        ha="center", va="bottom", fontsize=6.5, color=TEXT2)
        vals = [m[a]["metrics"][k] for a in archs for m in (v1, cs)]
        pad = 0.2 * (max(vals) - min(vals))
        ax.set_xlim(min(vals) - pad, max(vals) + pad)
        ax.set_title(title, loc="left")
        style(ax, "x")
    axes[0].set_yticks(range(len(archs)))
    axes[0].set_yticklabels([ARCH_LABEL[a] for a in archs])
    axes[0].set_ylim(len(archs) - 0.4, -0.75)
    handles = [Line2D([], [], marker="o", linestyle="", markersize=6, color=c, markeredgecolor="white") for c in (c_v1, c_cam)]
    legend_outside(fig, handles, ["Original Roboflow split", "Camera-disjoint split"])
    save(fig, "f542_soict_leakage", "fig:soict-leakage",
         "SoICT leakage diagnostic: test AP of the same detectors trained on the original random-frame split "
         "(681 test images) and on the camera-disjoint split (1\\,000 test images); the number above each pair is "
         "the change. The two runs also differ in training budget (24\\,000 vs.\\ at most 15\\,000 iterations).")


def accuracy_latency(rows):
    """One colour with direct labels: identity comes from the label (5 series exceed the all-pairs colour cap)."""
    t4 = [r for r in rows if r.get("hardware", {}).get("gpu_name", "").endswith("T4")]
    panels = [("ua_detrac", "UA-DETRAC (960×540)"), ("soict_v1", "SoICT original split (1280×720)")]
    place = {
        ("ua_detrac", "fcos"): ((0, 7), "center", "bottom"),
        ("ua_detrac", "faster_rcnn"): ((-7, 0), "right", "center"),
        ("ua_detrac", "retinanet"): ((0, -7), "center", "top"),
        ("soict_v1", "faster_rcnn"): ((0, -7), "center", "top"),
        ("soict_v1", "retinanet"): ((0, 7), "center", "bottom"),
        ("soict_v1", "fcos"): ((0, 7), "center", "bottom"),
    }
    fig, axes = new_fig(2.5, ncols=2)
    for ax, (g, title) in zip(axes, panels):
        rs = [r for r in t4 if r["group"] == g]
        for r in rs:
            x, y = r["timing"]["latency_mean_ms"], r["metrics"]["map"]
            ax.plot([r["timing"]["latency_p50_ms"], r["timing"]["latency_p99_ms"]], [y, y], color=NEUTRAL,
                    alpha=0.3, linewidth=2.5, solid_capstyle="round")
            ax.scatter([x], [y], s=40, color=NEUTRAL, edgecolor="white", linewidth=1.5, zorder=3)
            off, ha, va = place.get((g, r["arch"]), ((7, 0), "left", "center"))
            ax.annotate(f"{ARCH_LABEL[r['arch']]} · {r['timing']['fps_mean']:.1f} FPS", (x, y), xytext=off,
                        textcoords="offset points", fontsize=7, ha=ha, va=va, color=TEXT)
        ax.set_xlim(0, max(r["timing"]["latency_p99_ms"] for r in rs) * 1.35)
        ys = [r["metrics"]["map"] for r in rs]
        ax.set_ylim(min(ys) - 0.02, max(ys) + 0.025)
        ax.axvline(40, color=TEXT2, linewidth=1, linestyle=(0, (6, 4)))
        ax.annotate("25 FPS", (40, 1), xycoords=("data", "axes fraction"), xytext=(4, -2), textcoords="offset points",
                    fontsize=6.5, color=TEXT2, va="top")
        ax.set_title(title, loc="left")
        ax.set_xlabel("Latency per image (ms)")
        style(ax, "both")
    axes[0].set_ylabel(f"{AP_LABEL} (test)")
    save(fig, "f55_accuracy_latency", "fig:acc-latency",
         "Accuracy against latency per image on a Tesla T4 (batch 1, fp32; latency of \\texttt{model.predict}, image "
         "already on the GPU). The dot is the mean, the bar spans the 50th to the 99th percentile; the dashed line marks "
         "25~FPS. DETR is not shown because its speed was measured on a different GPU.")


def latency_distribution(rows):
    rs = [r for r in rows if r["group"] == "ua_detrac" and r.get("hardware", {}).get("gpu_name", "").endswith("T4")]
    data = [json.loads((ROOT / r["source"]).read_text())["latencies_ms"] for r in rs]
    fig, ax = new_fig(1.8)
    bp = ax.boxplot(data, orientation="horizontal", widths=0.38, whis=(1, 99), showfliers=False, patch_artist=True,
                    medianprops={"color": NEUTRAL_DARK, "linewidth": 2})
    for patch in bp["boxes"]:
        patch.set(facecolor="#b6d5f8", edgecolor=NEUTRAL, linewidth=1)
    for part in ("whiskers", "caps"):
        for line in bp[part]:
            line.set(color=NEUTRAL, linewidth=1)
    for i, r in enumerate(rs, start=1):
        ax.annotate(f"p50 {r['timing']['latency_p50_ms']:.0f} ms", (r["timing"]["latency_p99_ms"], i),
                    xytext=(6, 0), textcoords="offset points", va="center", fontsize=7, color=TEXT2)
    ax.set_yticks(range(1, len(rs) + 1))
    ax.set_yticklabels([ARCH_LABEL[r["arch"]] for r in rs])
    ax.set_ylim(len(rs) + 0.6, 0.4)
    ax.set_xlim(0, max(r["timing"]["latency_p99_ms"] for r in rs) * 1.18)
    ax.set_xlabel("Latency per image (ms)")
    style(ax, "x")
    save(fig, "f55_latency_distribution", "fig:latency-dist",
         "Per-image latency on the UA-DETRAC test set (5\\,625 frames), Tesla T4, batch 1, fp32. The box spans the "
         "25th to the 75th percentile, the dark line is the median and the whiskers reach the 1st and 99th percentiles.")


def val_curves():
    runs = []
    for d in sorted((RAW / "soict_camsplit").iterdir()):
        summ = json.loads((d / "run_summary.json").read_text())
        pts = [json.loads(line) for line in (d / "training_history.jsonl").read_text().splitlines() if line.strip()]
        pts = [(p["global_step"], p["metrics"]["map"]) for p in pts if p.get("event") != "train" and "map" in p.get("metrics", {})]
        runs.append((summ["architecture"], pts))
    runs.sort(key=lambda t: ARCH_ORDER.index(t[0]))
    fig, ax = new_fig(2.2)
    for arch, pts in runs:
        xs, ys = zip(*pts)
        ax.plot(xs, ys, color=COLOR[arch], linewidth=2, solid_capstyle="round", solid_joinstyle="round")
        ax.scatter(xs, ys, s=16, color=COLOR[arch], edgecolor="white", linewidth=1, zorder=3)
    ax.set_xlabel("Training iteration")
    ax.set_ylabel(f"Validation {AP_LABEL}")
    ax.xaxis.set_major_formatter(lambda v, _: f"{v / 1000:.0f}k")
    style(ax, "y")
    legend_outside(fig, [Line2D([], [], color=COLOR[a], linewidth=2) for a, _ in runs], [ARCH_LABEL[a] for a, _ in runs])
    save(fig, "f_appendix_soict_camsplit_val_curves", "fig:camsplit-val",
         "Validation AP at every checkpoint of the four detectors trained on the SoICT camera-disjoint split "
         "(one seed each). Consecutive checkpoints differ by up to about 0.1 AP.")


def write_figures_tex():
    lines = ["% Generated by results/plot_results.py -- one figure environment per figure.",
             "% Use: \\input{results/figures/figures.tex} or copy the block you need.", ""]
    for name, label, caption in CAPTIONS:
        lines += ["\\begin{figure}[t]", "  \\centering", f"  \\includegraphics[width=\\linewidth]{{results/figures/{name}.pdf}}",
                  f"  \\caption{{{caption}}}", f"  \\label{{{label}}}", "\\end{figure}", ""]
    (OUT / "figures.tex").write_text("\n".join(lines))


def main():
    rows = collect()
    by = lambda g: [r for r in rows if r["group"] == g]
    per_class(by("ua_detrac"), UA_CLASSES, "f52_ua_detrac_per_class", "fig:ua-per-class",
              "AP per class on the UA-DETRAC test set (5\\,625 frames); the first group is the AP over all classes.")
    subgroups(by("ua_detrac"))
    per_class(by("soict_v1"), SOICT_CLASSES, "f54_soict_v1_per_class", "fig:soict-v1-per-class",
              "AP per class on the SoICT original split (681 test images).")
    per_class(by("soict_camsplit"), SOICT_CLASSES, "f54_soict_camsplit_per_class", "fig:soict-cam-per-class",
              "AP per class on the SoICT camera-disjoint split (1\\,000 test images). DETR was not retrained on this split.")
    leakage({r["arch"]: r for r in by("soict_v1")}, {r["arch"]: r for r in by("soict_camsplit")})
    accuracy_latency(rows)
    latency_distribution(rows)
    val_curves()
    write_figures_tex()


if __name__ == "__main__":
    main()

"""Generate the result figures of Section 5 as vector PDFs in assets/figures/.

Every figure reads its numbers from assets/data/*.json, which record where each value comes from.
Run from the report folder:

    .venv-figures/bin/python scripts/make_figures.py

Set up the environment once with:

    uv venv .venv-figures && uv pip install --python .venv-figures/bin/python -r scripts/requirements-figures.txt

Colour follows the detector in every figure (validated categorical palette, slots 1-4; RetinaNet,
a supplementary baseline, is grey). Values printed on bars give a second encoding besides colour.
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "assets" / "data"
OUT = ROOT / "assets" / "figures"

COLORS = {"Faster R-CNN": "#257de0", "FCOS": "#f47230", "DETR": "#00b894",
          "YOLO26m": "#f2a600", "RetinaNet": "#8a8a8a"}
MAIN = ["Faster R-CNN", "FCOS", "DETR", "YOLO26m"]
BARS = ["Faster R-CNN", "FCOS", "RetinaNet", "DETR", "YOLO26m"]  # bar charts of Section 5
TEXT_W = 6.5  # inches, close to the text width of the report

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Latin Modern Roman", "CMU Serif", "cmr10", "DejaVu Serif"],
    "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True,
    "font.size": 8, "axes.titlesize": 9, "axes.labelsize": 8, "legend.fontsize": 8,
    "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#555555", "axes.linewidth": 0.6,
    "grid.color": "#e3e3e3", "grid.linewidth": 0.5,
    "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def panel_title(ax, text):
    ax.set_title(text, fontweight="bold", pad=6,
                 bbox=dict(boxstyle="round,pad=0.25", fc="#f0f0f0", ec="#cfcfcf", lw=0.5))


def grouped_bars(ax, groups, values, dets, ymax, sublabels=None):
    """values[g][d] -> bar; groups along x, one bar per detector."""
    n = len(dets)
    width = 0.8 / n
    for i, d in enumerate(dets):
        xs = [g + (i - (n - 1) / 2) * width for g in range(len(groups))]
        ys = [values[g][d] for g in groups]
        bars = ax.bar(xs, ys, width * 0.94, color=COLORS[d], label=d, zorder=2)
        for b, y in zip(bars, ys):
            ax.text(b.get_x() + b.get_width() / 2, y + ymax * 0.012, f"{y:.1f}", rotation=90,
                    ha="center", va="bottom", fontsize=6.3)
    ax.set_xticks(range(len(groups)))
    labels = groups if sublabels is None else [f"{g}\n{s}" for g, s in zip(groups, sublabels)]
    ax.set_xticklabels(labels)
    ax.set_ylim(0, ymax)
    ax.yaxis.grid(True, zorder=0)
    ax.tick_params(axis="x", length=0)


def legend_top(fig, dets):
    handles = [Patch(color=COLORS[d], label=d) for d in dets]
    fig.legend(handles=handles, loc="upper center", ncol=len(dets), frameon=False,
               bbox_to_anchor=(0.5, 1.10), handlelength=1.0, columnspacing=1.6)


def fig_main_benchmark():
    d = load("ua_detrac_main_benchmark.json")["detectors"]
    idx = {"AP$_{\\mathregular{50\u201395}}$": 0, "AP$_{50}$": 1, "AP$_{75}$": 2,
           "Car": 3, "Bus": 4, "Van": 5, "Others": 6}
    left = {g: {k: d[k][idx[g]] for k in BARS} for g in ["AP$_{\\mathregular{50\u201395}}$", "AP$_{50}$", "AP$_{75}$"]}
    right = {g: {k: d[k][idx[g]] for k in BARS} for g in ["Car", "Bus", "Van", "Others"]}
    fig, axes = plt.subplots(1, 2, figsize=(TEXT_W, 2.55), gridspec_kw={"width_ratios": [3, 4]}, sharey=True)
    grouped_bars(axes[0], list(left), left, BARS, 85)
    grouped_bars(axes[1], list(right), right, BARS, 85)
    panel_title(axes[0], "Overall")
    panel_title(axes[1], "Per-class AP$_{\\mathregular{50\u201395}}$")
    axes[0].set_ylabel("AP (points)")
    legend_top(fig, BARS)
    fig.tight_layout(w_pad=1.0)
    fig.savefig(OUT / "ua_detrac_main_benchmark.pdf")
    plt.close(fig)


def fig_subgroups():
    s = load("ua_detrac_subgroups.json")
    size, occ = s["coco_size_ap"], s["occlusion_recall_ar100"]
    fig, axes = plt.subplots(1, 2, figsize=(TEXT_W, 2.6))
    grouped_bars(axes[0], list(size), size, BARS, 72,
                 [f"$n$ = {size[g]['num_gt']:,}".replace(",", " ") for g in size])
    grouped_bars(axes[1], list(occ), occ, BARS, 72,
                 [f"$n$ = {occ[g]['num_gt']:,}".replace(",", " ") for g in occ])
    panel_title(axes[0], "COCO size: AP$_{\\mathregular{50\u201395}}$")
    panel_title(axes[1], "Occlusion level: recall AR@100")
    axes[0].set_ylabel("Points")
    legend_top(fig, BARS)
    fig.tight_layout(w_pad=1.5)
    fig.savefig(OUT / "ua_detrac_subgroups.pdf")
    plt.close(fig)


MARKERS = {"Faster R-CNN": "s", "FCOS": "^", "DETR": "D", "YOLO26m": "o", "RetinaNet": "v"}
ORDER = ["Faster R-CNN", "FCOS", "RetinaNet", "DETR", "YOLO26m"]
AP_LABEL = "AP$_{\\mathregular{50\u201395}}$ (points)"


def detector_legend(fig, names, extra=None):
    handles = [Line2D([], [], marker=MARKERS[n], ls="", ms=7.5, mfc=COLORS[n], mec=COLORS[n], label=n)
               for n in names]
    if extra:
        handles += extra
    fig.legend(handles=handles, loc="upper center", ncol=len(handles), frameon=False,
               bbox_to_anchor=(0.5, 1.09), handletextpad=0.3, columnspacing=1.3, fontsize=8.5)


def scatter_panel(ax, pts, xkey, open_set=()):
    for n in ORDER:
        if n not in pts:
            continue
        p = pts[n]
        hollow = n in open_set
        ax.scatter(p[xkey], p["ap"], s=70, marker=MARKERS[n], zorder=3, linewidth=1.4,
                   facecolor="white" if hollow else COLORS[n], edgecolor=COLORS[n])
    ax.grid(True, ls=":", lw=0.6, color="#bdbdbd", zorder=0)
    ax.tick_params(labelsize=8.5)


def fig_accuracy_compute():
    c = load("detector_compute.json")
    panels = [("ua_detrac", "UA-DETRAC", (60, 250), (38, 48)), ("soict_v1", "SoICT v1", (120, 420), (57, 63))]
    fig, axes = plt.subplots(1, 2, figsize=(TEXT_W, 2.9))
    for ax, (key, title, xl, yl) in zip(axes, panels):
        pts = {n: v for n, v in c[key].items() if n != "split"}
        scatter_panel(ax, pts, "gflops")
        ax.set_xlim(*xl)
        ax.set_ylim(*yl)
        ax.set_xlabel("GFLOPs per image", fontsize=9)
        panel_title(ax, title)
    axes[0].set_ylabel(AP_LABEL, fontsize=9)
    detector_legend(fig, [n for n in ORDER if n != "DETR"])
    fig.tight_layout(w_pad=2.0)
    fig.savefig(OUT / "accuracy_compute.pdf")
    plt.close(fig)


def fig_accuracy_latency():
    lat = load("detector_latency.json")
    panels = [("ua_detrac", "UA-DETRAC", (0, 140), (5, 50)), ("soict_v1", "SoICT v1", (0, 220), (42, 64))]
    fig, axes = plt.subplots(1, 2, figsize=(TEXT_W, 2.9))
    for ax, (key, title, xl, yl) in zip(axes, panels):
        pts = lat[key]
        open_set = {n for n, p in pts.items() if p["condition"] == "other_gpu"}
        scatter_panel(ax, {n: {"ap": p["ap"], "p50": p["p50"]} for n, p in pts.items()}, "p50", open_set)
        ax.axvline(40, ls="--", lw=0.8, color="#777777", zorder=1)
        ax.text(41, yl[1], "25 FPS", fontsize=7.5, color="#555555", ha="left", va="top")
        ax.set_xlim(*xl)
        ax.set_ylim(*yl)
        ax.set_xlabel("Median latency per image (ms)", fontsize=9)
        panel_title(ax, title)
    axes[0].set_ylabel(AP_LABEL, fontsize=9)
    open_handle = Line2D([], [], marker="o", ls="", ms=7.5, mfc="white", mec="#555555", mew=1.4,
                         label="other GPU")
    detector_legend(fig, ORDER, extra=[open_handle])
    fig.tight_layout(w_pad=2.0)
    fig.savefig(OUT / "accuracy_latency.pdf")
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    fig_main_benchmark()
    fig_subgroups()
    fig_accuracy_compute()
    fig_accuracy_latency()
    print("wrote", ", ".join(p.name for p in sorted(OUT.glob("*.pdf")) if p.stem in
                              {"ua_detrac_main_benchmark", "ua_detrac_subgroups", "accuracy_compute", "accuracy_latency"}))

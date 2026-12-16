"""Draw matched small-vehicle examples on UA-DETRAC (Figure: small-vehicle examples).

Reads assets/data/small_vehicle_examples.json (GT and predictions) and the UA-DETRAC frames:

    python scripts/make_small_vehicle_examples.py --images <DETRAC-Images/DETRAC-Images>

For each example, the crop is the window (a quarter of the frame width) that contains the most
small ground-truth vehicles. Detections with score >= THRESH are drawn green when they overlap a
ground-truth box with IoU >= 0.5 (class-agnostic) and red otherwise (detections at least 50% inside an
ignored region are dropped, as in the evaluator); small ground-truth vehicles
that no such detection covers are drawn as dashed yellow boxes.
"""
import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402
from PIL import Image  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
THRESH = 0.5
SMALL = 32 * 32
MODELS = ["Faster R-CNN", "FCOS", "RetinaNet", "YOLO26m"]
ROWS = ["sunny", "cloudy", "rainy", "night"]
CROP_W, CROP_H = 240, 135

plt.rcParams.update({"font.family": "serif", "font.serif": ["Latin Modern Roman", "DejaVu Serif"],
                     "font.size": 7, "pdf.fonttype": 42, "savefig.bbox": "tight",
                     "savefig.pad_inches": 0.02})


def area(b):
    return max(0.0, b[2] - b[0]) * max(0.0, b[3] - b[1])


def iou(a, b):
    inter = area([max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])])
    union = area(a) + area(b) - inter
    return inter / union if union > 0 else 0.0


def in_ignored(b, regions):
    """Same rule as the evaluator: a detection at least 50% inside an ignored region is dropped."""
    return any(area([max(b[0], g[0]), max(b[1], g[1]), min(b[2], g[2]), min(b[3], g[3])]) >= 0.5 * area(b)
               for g in regions)


def best_crop(small, width, height):
    best, best_n = (0, 0), -1
    for b in small:
        cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
        x0 = min(max(0, cx - CROP_W / 2), width - CROP_W)
        y0 = min(max(0, cy - CROP_H / 2), height - CROP_H)
        n = sum(1 for s in small if s[0] >= x0 and s[2] <= x0 + CROP_W and s[1] >= y0 and s[3] <= y0 + CROP_H)
        if n > best_n:
            best, best_n = (x0, y0), n
    return best


def box(ax, b, color, lw=1.0, ls="-"):
    ax.add_patch(Rectangle((b[0], b[1]), b[2] - b[0], b[3] - b[1], fill=False, ec=color, lw=lw, ls=ls))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--images", required=True, type=Path)
    parser.add_argument("--out", default=ROOT / "assets" / "figures" / "small_vehicle_examples.jpg", type=Path)
    args = parser.parse_args()
    data = json.loads((ROOT / "assets" / "data" / "small_vehicle_examples.json").read_text(encoding="utf-8"))

    cols = ["Ground truth"] + MODELS
    fig, axes = plt.subplots(len(ROWS), len(cols), figsize=(6.6, 0.95 * len(ROWS) + 0.3))
    for r, key in enumerate(ROWS):
        ex = data["examples"][key]
        img = Image.open(args.images / ex["image"]).convert("RGB")
        gt = [g["box"] for g in ex["gt"]]
        small = [b for b in gt if area(b) < SMALL]
        x0, y0 = best_crop(small, *img.size)
        crop = img.crop((x0, y0, x0 + CROP_W, y0 + CROP_H))
        for c, name in enumerate(cols):
            ax = axes[r][c]
            ax.imshow(crop, extent=(x0, x0 + CROP_W, y0 + CROP_H, y0), interpolation="lanczos")
            for ig in ex["ignored"]:
                ax.add_patch(Rectangle((ig[0], ig[1]), ig[2] - ig[0], ig[3] - ig[1], fc="black", alpha=0.45, lw=0))
            if c == 0:
                for b in gt:
                    box(ax, b, "#ffd400" if area(b) < SMALL else "white", lw=1.0 if area(b) < SMALL else 0.6)
                label = f"{ex['sequence']} #{ex['frame']} ({key})"
            else:
                dets = [p["box"] for p in ex["predictions"][name] if p["score"] >= THRESH
                        and not in_ignored(p["box"], ex["ignored"])]
                for d in dets:
                    box(ax, d, "#2ecc40" if any(iou(d, g) >= 0.5 for g in gt) else "#ff4136", lw=0.9)
                found = 0
                for s in small:
                    if s[0] >= x0 and s[2] <= x0 + CROP_W and s[1] >= y0 and s[3] <= y0 + CROP_H:
                        if any(iou(d, s) >= 0.5 for d in dets):
                            found += 1
                        else:
                            box(ax, s, "#ffd400", lw=1.0, ls=(0, (2, 1.5)))
                n_small = sum(1 for s in small if s[0] >= x0 and s[2] <= x0 + CROP_W and s[1] >= y0 and s[3] <= y0 + CROP_H)
                label = f"small found {found}/{n_small}"
            ax.set_xlim(x0, x0 + CROP_W)
            ax.set_ylim(y0 + CROP_H, y0)
            ax.set_xticks([])
            ax.set_yticks([])
            ax.set_xlabel(label, fontsize=6, labelpad=1.5)
            if r == 0:
                ax.set_title(name, fontsize=7.5, fontweight="bold", pad=3)
    fig.tight_layout(h_pad=0.4, w_pad=0.25)
    # JPEG keeps the photo crops small; a vector PDF would embed ~2 MB of resampled pixels.
    fig.savefig(args.out, dpi=250, pil_kwargs={"quality": 90})
    print("wrote", args.out)


if __name__ == "__main__":
    main()

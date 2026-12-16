#!/usr/bin/env python3
"""Aggregate every trained-model result used in Section 5 of main.tex.

Reads only the JSON files under results/raw/ (copied from the training/benchmark outputs,
see results/README.md) and writes results/summary.md, results/csv/*.csv and
results/tables/*.tex. Standard library only:  python3 results/aggregate_results.py
"""
from __future__ import annotations

import csv
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
ARCH_LABEL = {
    "faster_rcnn": "Faster R-CNN",
    "fcos": "FCOS",
    "retinanet": "RetinaNet",
    "detr": "DETR",
    "yolo26m": "YOLO26m",
}
ARCH_ORDER = ["faster_rcnn", "detr", "fcos", "retinanet", "yolo26m"]
UA_CLASSES = ["car", "bus", "van", "others"]
SOICT_CLASSES = ["car", "motorbike", "tourist bus", "truck"]


def load(path: Path):
    return json.loads(path.read_text())


def recipe(cfg: dict | None) -> dict:
    if not cfg:
        return {}
    t, o = cfg["training"], cfg["training"]["optimizer"]
    return dict(optimizer=o["name"], lr=o["lr"], backbone_lr=o.get("backbone_lr"), batch=cfg["loader"]["train_batch_size"],
                max_iter=t["max_iterations"], train_stride=cfg["data"]["train_stride"])


def init_label(cfg: dict) -> str:
    m = cfg["model"]
    if m.get("pretrained"):
        return "COCO (full detector)"
    if not m.get("pretrained_backbone"):
        return "scratch"
    if m["architecture"] == "yolo26m":
        return "COCO (backbone)"
    return "ImageNet (backbone)"


def gpu_short(row: dict) -> str:
    name = row.get("hardware", {}).get("gpu_name", "")
    return "T4" if "T4" in name else ("RTX PRO 6000" if "RTX PRO 6000" in name else name or "n/a")


def order_key(row: dict):
    return ARCH_ORDER.index(row["arch"]) if row["arch"] in ARCH_ORDER else 99


def collect() -> list[dict]:
    rows = []
    # Protocol v1: one benchmark pass per run (batch 1, Tesla T4, same split) -> accuracy + speed.
    bench_files = sorted((RAW / "benchmark_2026-12-14").glob("*.json")) + sorted((RAW / "benchmark_detr_2026-12-16").glob("*.json"))
    for f in bench_files:
        b = load(f)
        exp = b["experiment_id"]
        train_dir = RAW / "train_v1" / exp
        cfg_path, summ_path = train_dir / "resolved_config.json", train_dir / "run_summary.json"
        cfg = load(cfg_path) if cfg_path.exists() else None
        summ = load(summ_path) if summ_path.exists() else {}
        group = "ua_detrac" if b["dataset"] == "ua_detrac" else "soict_v1"
        rows.append(dict(
            group=group, arch=b["architecture"], exp=exp, metrics=b["metrics"],
            num_images=b["num_images"], score_thresh=b["score_thresh"],
            params_m=b["params"]["total_params"] / 1e6, gflops=b["gflops"],
            timing=b["timing"], memory=b["memory"], hardware=b["hardware"],
            init=init_label(cfg) if cfg else "n/a (no config)", stop=summ.get("stop_reason"), step=summ.get("global_step"),
            val_best=summ.get("best_metric"), test_stride=cfg["data"]["test_stride"] if cfg else None,
            source=f"raw/{f.parent.name}/{f.name}", **recipe(cfg),
        ))
    # SoICT camera-disjoint re-train (Kaggle, 2026-12-16): accuracy only (same architectures -> same speed).
    for d in sorted((RAW / "soict_camsplit").iterdir()):
        ev = load(d / "eval_test_best.json")
        cfg = load(d / "resolved_config.json")
        summ = load(d / "run_summary.json")
        rows.append(dict(
            group="soict_camsplit", arch=summ["architecture"], exp=summ["experiment_id"], metrics=ev,
            num_images=ev["num_images"], score_thresh=ev.get("score_thresh"),
            init=init_label(cfg), stop=summ.get("stop_reason"), step=summ.get("global_step"),
            val_best=summ.get("best_metric"), test_stride=cfg["data"]["test_stride"],
            source=f"raw/soict_camsplit/{d.name}/eval_test_best.json", **recipe(cfg),
        ))
    return sorted(rows, key=lambda r: (r["group"], order_key(r)))


def pct(x) -> str:
    return "--" if x is None or x < 0 else f"{x:.3f}"


def sub(row, family, name, key="map"):
    return row["metrics"].get("subgroups", {}).get(family, {}).get(name, {}).get(key)


def write_csv(name: str, header: list[str], body: list[list]):
    (ROOT / "csv").mkdir(exist_ok=True)
    with open(ROOT / "csv" / f"{name}.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(body)


def md_table(header, body) -> str:
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in body]
    return "\n".join(out)


def fmt_lr(x: float) -> str:
    k = round(math.log10(x))
    return f"$10^{{{k}}}$" if abs(x - 10 ** k) < 1e-12 else f"{x:g}"


def tex_esc(s) -> str:
    return str(s).replace("_", "\\_").replace("%", "\\%").replace("#", "\\#")


def bold_best(body: list[list], cols) -> list[list]:
    """Bold the maximum of each column in cols, ignoring count rows (first cell starting with #)."""
    body = [list(r) for r in body]
    data = [r for r in body if not str(r[0]).startswith("#")]
    for c in cols:
        vals = [float(r[c]) for r in data if r[c] not in ("--", "")]
        if vals:
            best = max(vals)
            for r in data:
                if r[c] not in ("--", "") and float(r[c]) == best:
                    r[c] = "\\textbf{" + r[c] + "}"
    return body


def tex_table(name, caption, label, header, body, align, groups=None, header_top=None, resize=False):
    """booktabs table. header is raw LaTeX; body cells are escaped unless already LaTeX (start with a backslash).
    groups: list of row-index lists, a midrule is put between them. header_top: raw LaTeX row above header."""
    def cell(c):
        s = str(c)
        if re.fullmatch(r"\d{4,}", s):  # thousands separator for counts
            return re.sub(r"(\d)(?=(\d{3})+$)", r"\1\\,", s)
        return s if s.startswith("\\") or s.startswith("$") else tex_esc(s)
    rows_tex = [" & ".join(cell(c) for c in r) + " \\\\" for r in body]
    if groups:
        out_rows = []
        for gi, idx in enumerate(groups):
            if gi:
                out_rows.append("\\midrule")
            out_rows += [rows_tex[i] for i in idx]
        rows_tex = out_rows
    tab = [f"\\begin{{tabular}}{{{align}}}", "\\toprule"]
    if header_top:
        tab.append(header_top)
    tab += [" & ".join(header) + " \\\\", "\\midrule", *rows_tex, "\\bottomrule", "\\end{tabular}"]
    if resize:
        tab = ["\\resizebox{\\linewidth}{!}{%", *tab, "}"]
    lines = ["% Generated by results/aggregate_results.py -- do not edit by hand.",
             "\\begin{table}[t]", "\\centering", "\\small", f"\\caption{{{caption}}}", f"\\label{{{label}}}", *tab,
             "\\end{table}", ""]
    (ROOT / "tables").mkdir(exist_ok=True)
    (ROOT / "tables" / f"{name}.tex").write_text("\n".join(lines))


AP = lambda sub="": f"$\\mathrm{{AP}}_{{{sub}}}$" if sub else "$\\mathrm{AP}$"
AP_HEAD = [AP("50\\text{--}95"), AP("50"), AP("75")]
AR_HEAD = "$\\mathrm{AR}_{100}$"
GROUP_LABEL = {"ua_detrac": "UA-DETRAC", "soict_v1": "SoICT, original split", "soict_camsplit": "SoICT, camera-disjoint"}


def main():
    rows = collect()
    by = lambda g: [r for r in rows if r["group"] == g]
    md = ["# Aggregated results (generated by aggregate_results.py)", "",
          "AP values are in [0, 1] (COCO convention). Sources: see results/README.md. Every number below comes from results/raw/.", ""]

    # 5.2 UA-DETRAC main
    ua = by("ua_detrac")
    h = ["Model", "Init", "AP", "AP50", "AP75", "AR100"] + [f"AP {c}" for c in UA_CLASSES] + ["Val AP (best)", "Test imgs"]
    b = [[ARCH_LABEL[r["arch"]], r["init"], pct(r["metrics"]["map"]), pct(r["metrics"]["map_50"]),
          pct(r["metrics"]["map_75"]), pct(r["metrics"]["mar_100"])]
         + [pct(r["metrics"]["per_class"].get(c, {}).get("ap")) for c in UA_CLASSES]
         + [pct(r["val_best"]), r["num_images"]] for r in ua]
    write_csv("t52_ua_detrac_main", h, b)
    tb = [[x[0]] + x[2:10] for x in b]
    tex_table("t52_ua_detrac_main", "Main benchmark on the UA-DETRAC test set (40 test videos, every tenth frame: 5\\,625 frames). "
              "Best value per column in bold.", "tab:ua-main",
              ["Detector", *AP_HEAD, AR_HEAD, "Car", "Bus", "Van", "Others"], bold_best(tb, range(1, 9)), "lrrrrrrrr",
              header_top=" & \\multicolumn{4}{c}{All classes} & \\multicolumn{4}{c}{" + AP("50\\text{--}95") + " per class} \\\\ "
                         "\\cmidrule(lr){2-5}\\cmidrule(l){6-9}")
    md += ["## 5.2 UA-DETRAC main benchmark", "", md_table(h, b), ""]

    # 5.3 UA-DETRAC subgroups
    fams = [("size_coco", ["small", "medium", "large"]), ("size_detrac", ["small", "medium", "large"]),
            ("occlusion_level", ["none", "partial", "heavy"]), ("occlusion_source", ["vehicle", "background"])]
    cols = [(f, n) for f, ns in fams for n in ns]
    h = ["Model"] + [f"{f}:{n}" for f, n in cols]
    for key, title in (("map", "AP"), ("map_50", "AP50"), ("mar_100", "AR100")):
        b = [[ARCH_LABEL[r["arch"]]] + [pct(sub(r, f, n, key)) for f, n in cols] for r in ua]
        b.append(["#GT"] + [str(sub(ua[0], f, n, "num_gt")) for f, n in cols])
        write_csv(f"t53_ua_detrac_subgroups_{key}", h, b)
        md += [f"## 5.3 UA-DETRAC subgroups ({title})", "", md_table(h, b), ""]
        if key == "map":
            tex_table("t53_ua_detrac_subgroups_ap", "UA-DETRAC test " + AP("50\\text{--}95") + " by object size (COCO area "
                      "thresholds and UA-DETRAC thresholds) and by occlusion level and source. The last row gives the number of "
                      "ground-truth boxes in each group. Best value per column in bold.", "tab:ua-subgroups",
                      ["Detector", "S", "M", "L", "S", "M", "L", "None", "Partial", "Heavy", "Vehicle", "Backgr."],
                      bold_best(b, range(1, 12)), "l" + "r" * 11, resize=True,
                      header_top=" & \\multicolumn{3}{c}{Size (COCO)} & \\multicolumn{3}{c}{Size (UA-DETRAC)} & "
                                 "\\multicolumn{3}{c}{Occlusion level} & \\multicolumn{2}{c}{Occluded by} \\\\ "
                                 "\\cmidrule(lr){2-4}\\cmidrule(lr){5-7}\\cmidrule(lr){8-10}\\cmidrule(l){11-12}")

    # 5.4 SoICT v1 (random-frame split) and camera-disjoint split
    for g, title, label in (("soict_v1", "SoICT 2024, original Roboflow split", "tab:soict-v1"),
                            ("soict_camsplit", "SoICT 2024, camera-disjoint split", "tab:soict-camsplit")):
        rs = by(g)
        h = ["Model", "Init", "AP", "AP50", "AP75", "APs", "APm", "APl", "AR100"] + [f"AP {c}" for c in SOICT_CLASSES] + ["Val AP (best)", "Test imgs"]
        b = [[ARCH_LABEL[r["arch"]], r["init"]] + [pct(r["metrics"][k]) for k in ("map", "map_50", "map_75", "map_small", "map_medium", "map_large", "mar_100")]
             + [pct(r["metrics"]["per_class"].get(c, {}).get("ap")) for c in SOICT_CLASSES]
             + [pct(r["val_best"]), r["num_images"]] for r in rs]
        write_csv(f"t54_{g}", h, b)
        tb = [[x[0]] + x[2:13] for x in b]
        tex_table(f"t54_{g}", re.sub(r"(\d),(\d{3})", r"\1\\,\2", f"{title}: test results ({rs[0]['num_images']:,} images). Best value per column in bold."),
                  label, ["Detector", *AP_HEAD, AP("S"), AP("M"), AP("L"), AR_HEAD, "Car", "Motorbike", "Tourist bus", "Truck"],
                  bold_best(tb, range(1, 12)), "l" + "r" * 11, resize=True,
                  header_top=" & \\multicolumn{7}{c}{All classes} & \\multicolumn{4}{c}{" + AP("50\\text{--}95") + " per class} \\\\ "
                             "\\cmidrule(lr){2-8}\\cmidrule(l){9-12}")
        md += [f"## 5.4 {title}", "", md_table(h, b), ""]

    # 5.4.2 leakage diagnostic: same architecture, random-frame split vs camera-disjoint split
    v1 = {r["arch"]: r for r in by("soict_v1")}
    cs = {r["arch"]: r for r in by("soict_camsplit")}
    h = ["Model", "AP v1", "AP cam", "dAP", "AP50 v1", "AP50 cam", "dAP50", "APs v1", "APs cam", "dAPs", "Val-Test gap v1", "Val-Test gap cam"]
    b = []
    for a in ARCH_ORDER:
        if a in v1 and a in cs:
            m1, m2 = v1[a]["metrics"], cs[a]["metrics"]
            d = lambda k: f"{m2[k] - m1[k]:+.3f}"
            b.append([ARCH_LABEL[a], pct(m1["map"]), pct(m2["map"]), d("map"), pct(m1["map_50"]), pct(m2["map_50"]), d("map_50"),
                      pct(m1["map_small"]), pct(m2["map_small"]), d("map_small"),
                      f"{v1[a]['val_best'] - m1['map']:+.3f}", f"{cs[a]['val_best'] - m2['map']:+.3f}"])
    write_csv("t542_soict_leakage", h, b)
    tex_table("t542_soict_leakage", "SoICT leakage diagnostic: test results of the same detectors trained on the original "
              "random-frame split (orig., 681 test images) and on the camera-disjoint split (cam., 1\\,000 test images); "
              "$\\Delta$ = cam. $-$ orig. The two settings also differ in training budget (Table~\\ref{tab:runs}).",
              "tab:soict-leakage",
              ["Detector", "orig.", "cam.", "$\\Delta$", "orig.", "cam.", "$\\Delta$", "orig.", "cam.", "$\\Delta$"],
              [x[:10] for x in b], "l" + "r" * 9,
              header_top=" & \\multicolumn{3}{c}{" + AP("50\\text{--}95") + "} & \\multicolumn{3}{c}{" + AP("50") + "} & "
                         "\\multicolumn{3}{c}{" + AP("S") + "} \\\\ \\cmidrule(lr){2-4}\\cmidrule(lr){5-7}\\cmidrule(l){8-10}")
    md += ["## 5.4.2 SoICT leakage diagnostic (camera-disjoint minus original split)", "",
           "Val-Test gap = best val AP minus test AP of the same run (positive = val higher).", "", md_table(h, b), ""]

    # 5.5 speed / resources (protocol v1 benchmark only)
    h = ["Dataset", "Model", "GPU", "Params (M)", "GFLOPs", "Mean (ms)", "Std (ms)", "P50", "P95", "P99", "FPS", "Peak VRAM alloc (MB)", "Peak VRAM reserved (MB)", "AP", "AP50", "Images"]
    b = []
    for g in ("ua_detrac", "soict_v1"):
        for r in by(g):
            t, mem = r["timing"], r["memory"]
            gf = "N/A" if r["gflops"] is None else f"{r['gflops']:.1f}"
            b.append([g, ARCH_LABEL[r["arch"]], gpu_short(r), f"{r['params_m']:.2f}", gf, f"{t['latency_mean_ms']:.1f}",
                      f"{t['latency_std_ms']:.1f}", f"{t['latency_p50_ms']:.1f}", f"{t['latency_p95_ms']:.1f}", f"{t['latency_p99_ms']:.1f}",
                      f"{t['fps_mean']:.1f}", f"{mem['peak_allocated_mb']:.0f}", f"{mem['peak_reserved_mb']:.0f}",
                      pct(r["metrics"]["map"]), pct(r["metrics"]["map_50"]), r["num_images"]])
    write_csv("t55_speed", h, b)
    hws = {}
    for r in rows:
        if "hardware" in r:
            hw = r["hardware"]
            hws[gpu_short(r)] = f"{hw.get('gpu_name')}, torch {hw.get('torch_version')}, CUDA {hw.get('cuda_version')}, cudnn.benchmark={hw.get('cudnn_benchmark')}"
    speed_rows, groups = [], []
    for g in ("ua_detrac", "soict_v1"):
        rows_g = sorted([x for x in b if x[0] == g], key=lambda x: x[2] != "T4")
        groups.append(list(range(len(speed_rows), len(speed_rows) + len(rows_g))))
        speed_rows += [[GROUP_LABEL[g] if i == 0 else "", x[1], x[2], x[3], x[4], x[5], x[7], x[9], x[10], x[11], x[13]]
                       for i, x in enumerate(rows_g)]
    tex_table("t55_speed", "Speed and resource cost per image, batch 1, FP32. Latency covers the prediction call "
              "(normalisation, forward pass, decoding and NMS) with the image already on the GPU. Rows measured on "
              "different GPUs are not comparable; DETR was timed on an RTX PRO 6000, the others on a Tesla T4.",
              "tab:speed", ["Dataset", "Detector", "GPU", "Params (M)", "GFLOPs", "Mean (ms)", "P50 (ms)", "P99 (ms)", "FPS",
                            "VRAM (MB)", AP("50\\text{--}95")],
              speed_rows, "lllrrrrrrrr", groups=groups, resize=True)
    md += ["## 5.5 Speed and resources", "", "Hardware (batch 1, fp32 for every run):", ""] + [f"- {k}: {v}" for k, v in hws.items()]
    md += ["", "Latency/FPS/VRAM are only comparable between rows with the same GPU.", "", md_table(h, b), ""]

    # 5.1 run table (actual recipe of every run)
    body, groups = [], []
    for g in ("ua_detrac", "soict_v1", "soict_camsplit"):
        rs = by(g)
        groups.append(list(range(len(body), len(body) + len(rs))))
        for i, r in enumerate(rs):
            if r.get("optimizer"):
                name = {"sgd": "SGD", "musgd": "MuSGD", "adamw": "AdamW"}.get(r["optimizer"], r["optimizer"])
                opt = f"{name}, {fmt_lr(r['lr'])}" + (f" / {fmt_lr(r['backbone_lr'])}" if r.get("backbone_lr") else "")
            else:
                opt = "--"
            stop = "--" if r.get("step") is None else f"{r['step']:,} ({'early stop' if r['stop'] == 'early_stopping' else 'max.'})"
            body.append([GROUP_LABEL[g] if i == 0 else "", ARCH_LABEL[r["arch"]], r["init"] if r["init"] != "n/a (no config)" else "--",
                         opt, r.get("batch", "--"), "--" if not r.get("max_iter") else f"{r['max_iter']:,}", stop,
                         r["score_thresh"]])
    tex_table("t51_runs", "Training runs. Initialisation is the pre-training of the backbone. Optimiser gives the learning rate "
              "(transformer / backbone for DETR). The UA-DETRAC DETR run has no stored configuration, so its recipe is not listed. "
              "Score thr.\\ is the confidence threshold used at evaluation.", "tab:runs",
              ["Dataset / split", "Detector", "Initialisation", "Optimiser, LR", "Batch", "Max.\\ iter.", "Stopped at", "Score thr."],
              [[re.sub(r"(\d),(\d{3})", r"\1\\,\2", c) if isinstance(c, str) else c for c in r] for r in body],
              "lllllrll", groups=groups, resize=True)

    # run inventory
    h = ["Group", "Model", "experiment_id", "Init", "Stop", "Step", "Val AP best", "Test imgs", "Test stride", "Score thresh", "Source"]
    b = [[r["group"], ARCH_LABEL[r["arch"]], r["exp"], r["init"], r["stop"], r["step"], pct(r["val_best"]), r["num_images"],
          r["test_stride"], r["score_thresh"], r["source"]] for r in rows]
    write_csv("runs_inventory", h, b)
    md += ["## Run inventory", "", md_table(h, b), ""]
    (ROOT / "summary.md").write_text("\n".join(md))
    print(f"{len(rows)} runs aggregated -> summary.md, csv/, tables/")


if __name__ == "__main__":
    main()

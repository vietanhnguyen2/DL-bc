#!/usr/bin/env python3
"""Aggregate every trained-model result used in Section 5 of main.tex.

Reads only the JSON files under results/raw/ (copied from the training/benchmark outputs,
see results/README.md) and writes results/summary.md, results/csv/*.csv and
results/tables/*.tex. Standard library only:  python3 results/aggregate_results.py
"""
from __future__ import annotations

import csv
import json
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
            source=f"raw/{f.parent.name}/{f.name}",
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
            source=f"raw/soict_camsplit/{d.name}/eval_test_best.json",
        ))
    # Small-object improvements, camera-disjoint SoICT (Kaggle T4, 2026-12-16): each run changes a baseline in soict_camsplit.
    for d in sorted((RAW / "soict_camsplit_improved").iterdir()):
        ev = load(d / "eval_test_best.json")
        cfg = load(d / "resolved_config.json")
        summ = load(d / "run_summary.json")
        eff = load(d / "efficiency_benchmark.json")
        rows.append(dict(
            group="soict_camsplit_improved", arch=summ["architecture"], exp=summ["experiment_id"], metrics=ev,
            num_images=ev["num_images"], score_thresh=ev.get("score_thresh"), config=cfg, efficiency=eff,
            init=init_label(cfg), stop=summ.get("stop_reason"), step=summ.get("global_step"),
            val_best=summ.get("best_metric"), test_stride=cfg["data"]["test_stride"],
            source=f"raw/soict_camsplit_improved/{d.name}/eval_test_best.json",
        ))
    return sorted(rows, key=lambda r: (r["group"], order_key(r)))


def changes(cfg: dict) -> str:
    """Short description of what an improvement run changes relative to its baseline."""
    m, d = cfg["model"].get("extra", {}), cfg["data"]
    out = []
    if m.get("anchor_preset") == "small" or m.get("anchor_base_sizes", [32])[0] < 32:
        out.append("small anchors")
    loss = m.get("roi_box_loss") or m.get("box_loss")
    if loss and loss != "smooth_l1":
        out.append(loss.upper().replace("_", "+"))
    if m.get("nwd_weight") and "NWD" not in " ".join(out):
        out.append(f"NWD (w={m['nwd_weight']})")
    if d.get("scale_jitter_prob"):
        lo, hi = d["scale_jitter_range"]
        out.append(f"scale jitter {lo}-{hi}")
    return ", ".join(out)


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


def tex_table(name, caption, label, header, body, align, bold_cols=()):
    """booktabs table; bold the best (max) value of each column index in bold_cols."""
    body = [list(r) for r in body]
    for c in bold_cols:
        data = [r for r in body if not str(r[0]).startswith("#")]  # skip count rows such as #GT
        vals = [float(r[c]) for r in data if r[c] not in ("--", "")]
        if vals:
            best = max(vals)
            for r in data:
                if r[c] not in ("--", "") and float(r[c]) == best:
                    r[c] = "\\textbf{" + r[c] + "}"
    esc = lambda s: str(s).replace("_", "\\_").replace("%", "\\%").replace("#", "\\#")
    lines = [
        "% Generated by results/aggregate_results.py -- do not edit by hand.",
        "\\begin{table}[t]", "\\centering", "\\small", f"\\caption{{{caption}}}", f"\\label{{{label}}}",
        f"\\begin{{tabular}}{{{align}}}", "\\toprule", " & ".join(esc(h) for h in header) + " \\\\", "\\midrule",
    ]
    lines += [" & ".join(esc(c) if not str(c).startswith("\\textbf") else str(c) for c in r) + " \\\\" for r in body]
    lines += ["\\bottomrule", "\\end{tabular}", "\\end{table}", ""]
    (ROOT / "tables").mkdir(exist_ok=True)
    (ROOT / "tables" / f"{name}.tex").write_text("\n".join(lines))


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
    tex_table("t52_ua_detrac_main", "Main benchmark on the UA-DETRAC test set.", "tab:ua-main",
              h[:-2], [x[:-2] for x in b], "ll" + "r" * (len(h) - 4), bold_cols=range(2, len(h) - 2))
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
            short = ["Model", "S", "M", "L", "S", "M", "L", "None", "Partial", "Heavy", "Veh.", "Bkg."]
            tex_table("t53_ua_detrac_subgroups_ap", "UA-DETRAC AP by size (COCO thresholds, DETRAC thresholds) and occlusion level/source.",
                      "tab:ua-subgroups", short, b, "l" + "r" * (len(short) - 1), bold_cols=range(1, len(short)))

    # 5.4 SoICT v1 (random-frame split) and camera-disjoint split
    for g, title, label in (("soict_v1", "SoICT 2024, original Roboflow split", "tab:soict-v1"),
                            ("soict_camsplit", "SoICT 2024, camera-disjoint split", "tab:soict-camsplit")):
        rs = by(g)
        h = ["Model", "Init", "AP", "AP50", "AP75", "APs", "APm", "APl", "AR100"] + [f"AP {c}" for c in SOICT_CLASSES] + ["Val AP (best)", "Test imgs"]
        b = [[ARCH_LABEL[r["arch"]], r["init"]] + [pct(r["metrics"][k]) for k in ("map", "map_50", "map_75", "map_small", "map_medium", "map_large", "mar_100")]
             + [pct(r["metrics"]["per_class"].get(c, {}).get("ap")) for c in SOICT_CLASSES]
             + [pct(r["val_best"]), r["num_images"]] for r in rs]
        write_csv(f"t54_{g}", h, b)
        tex_table(f"t54_{g}", f"{title}: test AP.", label, h[:-2], [x[:-2] for x in b],
                  "ll" + "r" * (len(h) - 4), bold_cols=range(2, len(h) - 2))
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
    tex_table("t542_soict_leakage", "SoICT leakage diagnostic: test AP with the original random-frame split (v1) and the camera-disjoint split (cam); $\\Delta$ = cam $-$ v1.",
              "tab:soict-leakage", h[:10], [x[:10] for x in b], "l" + "r" * 9)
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
    ua_b = sorted([x for x in b if x[0] == "ua_detrac"], key=lambda x: x[2] != "T4")
    tex_table("t55_speed_ua_detrac", "Speed and resource cost on UA-DETRAC test images (540$\\times$960), batch 1, fp32. Latency = model.predict (pre-processing, forward, post-processing/NMS), image already on GPU. "
              "Rows measured on different GPUs are not directly comparable.",
              "tab:speed", ["Model", "GPU", "Params (M)", "GFLOPs", "Mean (ms)", "P50", "P95", "P99", "FPS", "VRAM (MB)", "AP"],
              [[x[1], x[2], x[3], x[4], x[5], x[7], x[8], x[9], x[10], x[11], x[13]] for x in ua_b], "ll" + "r" * 9)
    md += ["## 5.5 Speed and resources", "", "Hardware (batch 1, fp32 for every run):", ""] + [f"- {k}: {v}" for k, v in hws.items()]
    md += ["", "Latency/FPS/VRAM are only comparable between rows with the same GPU.", "", md_table(h, b), ""]

    # 5.6 small-object improvements vs the camera-disjoint baseline of the same architecture
    imp = by("soict_camsplit_improved")
    speed = {r["arch"]: r for r in by("soict_v1")}
    keys = [("AP", lambda m: m["map"]), ("AP50", lambda m: m["map_50"]), ("AP75", lambda m: m["map_75"]),
            ("APs", lambda m: m["map_small"]), ("APm", lambda m: m["map_medium"]), ("APl", lambda m: m["map_large"]),
            ("AR100", lambda m: m["mar_100"]),
            ("APs50", lambda m: m["subgroups"]["size_coco"]["small"]["map_50"]),
            ("ARs100", lambda m: m["subgroups"]["size_coco"]["small"]["mar_100"]),
            ("AP DETRAC-small", lambda m: m["subgroups"]["size_detrac"]["small"]["map"])]
    h = ["Model", "Changes", "Run"] + [k for k, _ in keys] + ["Val AP (best)", "Stop", "Step"]
    b, d_rows, cost = [], [], []
    for r in imp:
        base = cs[r["arch"]]
        for tag, x in (("baseline", base), ("improved", r)):
            b.append([ARCH_LABEL[r["arch"]], changes(r["config"]), tag] + [pct(f(x["metrics"])) for _, f in keys]
                     + [pct(x["val_best"]), x["stop"], x["step"]])
        d_rows.append([ARCH_LABEL[r["arch"]], changes(r["config"])]
                      + [f"{f(r['metrics']) - f(base['metrics']):+.3f}" for _, f in keys]
                      + [f"{r['val_best'] - base['val_best']:+.3f}"])
        e, s = r["efficiency"], speed.get(r["arch"])
        cost.append([ARCH_LABEL[r["arch"]], f"{e['total_params_m']:.2f}", f"{s['params_m']:.2f}" if s else "--",
                     f"{e['gflops']:.1f}", f"{s['gflops']:.1f}" if s and s["gflops"] else "--",
                     f"{e['latency_mean_ms']:.1f}", f"{s['timing']['latency_mean_ms']:.1f}" if s else "--"])
    write_csv("t56_small_improvements", h, b)
    hd = ["Model", "Changes"] + [f"d{k}" for k, _ in keys] + ["dVal AP"]
    write_csv("t56_small_improvements_delta", hd, d_rows)
    hc = ["Model", "Params improved (M)", "Params baseline (M)", "GFLOPs improved", "GFLOPs baseline",
          "Latency improved (ms)", "Latency baseline (ms)"]
    write_csv("t56_small_improvements_cost", hc, cost)
    tex_table("t56_small_improvements",
              "Small-vehicle changes on the camera-disjoint SoICT split (1\\,000 test images): test metrics of each change and of the "
              "baseline of the same architecture. APs50, ARs100: COCO small boxes ($<32^2$); DETRAC-small: UA-DETRAC size thresholds.",
              "tab:small-vehicle-improvements", ["Model", "Run", "AP", "AP50", "APs", "APs50", "ARs100", "AP DETRAC-small", "AR100"],
              [[x[0], x[2], x[3], x[4], x[6], x[10], x[11], x[12], x[9]] for x in b], "ll" + "r" * 7)
    md += ["## 5.6 Small-object improvements (camera-disjoint SoICT, vs. baseline of the same architecture)", "",
           "Each improvement run uses the baseline recipe of raw/soict_camsplit/ plus the listed changes (seed 42, 15k iterations max). "
           "APs50 / ARs100 = AP@0.5 / AR@100 on COCO small boxes (area < 32^2, 2,160 GT).", "",
           md_table(h, b), "", "Difference improved - baseline:", "", md_table(hd, d_rows), "",
           "Cost. Improved runs: efficiency_benchmark.json written by the training notebook (200 test images, T4). "
           "Baseline: benchmark_2026-12-14 on the original SoICT split (T4, src.cli.compare). Two different timing scripts, "
           "so latency is indicative only; parameters and GFLOPs are comparable.", "", md_table(hc, cost), ""]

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

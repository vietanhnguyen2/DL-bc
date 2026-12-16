# results/: số liệu thực nghiệm cho mục 5 của `main.tex`

Mọi bảng trong mục 5 phải sinh từ thư mục này, không gõ tay số liệu.

```bash
python3 results/aggregate_results.py   # chỉ dùng thư viện chuẩn
```

Vẽ hình (cần matplotlib, dùng chung nguồn với bảng):

```bash
uv run --no-project --with matplotlib python results/plot_results.py
```

Ghi ra `figures/<tên>.pdf` (chèn vào LaTeX bằng `\includegraphics`) và `.png` (xem nhanh):

| Hình | Mục | Nội dung |
| --- | --- | --- |
| `f52_ua_detrac_per_class` | 5.2 | AP từng lớp và AP chung của 5 model trên UA-DETRAC |
| `f53_ua_detrac_subgroups` | 5.3 | AP theo kích thước (COCO) và mức che khuất, kèm số GT |
| `f54_soict_v1_per_class`, `f54_soict_camsplit_per_class` | 5.4 | AP từng lớp trên SoICT, split gốc và split tách camera |
| `f542_soict_leakage` | 5.4.2 | AP, AP50, AP small: split gốc so với split tách camera (dumbbell) |
| `f55_accuracy_latency` | 5.5 | AP theo latency trên T4 (chấm = trung bình, vạch = p50 đến p99), mốc 25 FPS |
| `f55_latency_distribution` | 5.5 | Phân bố latency từng ảnh trên UA-DETRAC (p1 đến p99) |
| `f_appendix_soict_camsplit_val_curves` | Phụ lục / 5.6 | Val AP qua từng checkpoint, cho thấy mức dao động khi chỉ có 1 seed |

Hình không có tiêu đề chung: caption LaTeX đóng vai tiêu đề và chứa các ghi chú. Script ghi sẵn
`figures/figures.tex` gồm môi trường `figure` (đường dẫn, caption, label) cho từng hình.

Mỗi detector giữ một màu cố định ở mọi hình. Hình accuracy–latency dùng một màu kèm nhãn trực tiếp và
không có DETR, vì DETR đo trên GPU khác.

Script bảng đọc `raw/` và ghi ra:
- `summary.md`: mọi bảng dạng Markdown.
- `csv/*.csv`: dùng cho đồ thị (pgfplots) hoặc kiểm tra.
- `tables/*.tex`: bảng booktabs, chèn vào báo cáo bằng `\input{results/tables/<tên>.tex}`.

## Nguồn dữ liệu trong `raw/` (tổng hợp ngày 2026-12-16)

| Thư mục | Nội dung | Nguồn gốc |
| --- | --- | --- |
| `benchmark_2026-12-14/` | 8 run (Faster R-CNN, FCOS, RetinaNet, YOLO26m × UA-DETRAC, SoICT split gốc): mAP, theo lớp, theo nhóm, latency, VRAM, GFLOPs | Notebook benchmark Kaggle (`src.cli.compare`, nhánh `feat/model-benchmark` của repo VehicleDetection), chạy ngày 2026-12-14 trên 1× Tesla T4, batch 1, fp32 |
| `train_v1/<experiment_id>/` | Config, run_summary và eval lúc train của 8 run trên | `vd-trained-models-v3.zip` (Kaggle dataset `models`) |
| `benchmark_detr_2026-12-16/` | 2 run DETR (UA-DETRAC, SoICT split gốc): cùng định dạng benchmark, cùng tập test | Drive nhóm `benchmark_detr_20261216_071401`, đo trên **RTX PRO 6000 Blackwell** (xem `SOURCE.txt`) |
| `soict_camsplit/<experiment_id>/` | 4 run SoICT train lại theo split tách camera: chỉ có số chính xác | 4 notebook Kaggle của các thành viên (link trong `SOURCE.txt`), tải ngày 2026-12-16 |
| `soict_camsplit_improved/<experiment_id>/` | 3 run cải tiến xe nhỏ trên split tách camera (Faster R-CNN, RetinaNet, YOLO26m): eval test/val, config, lịch sử train, `efficiency_benchmark.json` | 3 notebook Kaggle (link trong `SOURCE.txt`), T4, tải ngày 2026-12-16 |

## Các nhóm run

| Nhóm | Số run hiện có | Còn thiếu |
| --- | --- | --- |
| `ua_detrac` | 5 (có DETR) | |
| `soict_v1` (split Roboflow gốc, 4.804/1.407/681 ảnh) | 5 (có DETR) | |
| `soict_camsplit` (dataset `phamduccuong05/soict-camera-split`, test 1000 ảnh) | 4 | DETR chưa train lại |
| `soict_camsplit_improved` (cùng split, so với baseline cùng kiến trúc ở `soict_camsplit`) | 3 | FCOS, DETR; chưa có run trên UA-DETRAC |

## Lưu ý trước khi viết kết luận

1. **Tập test UA-DETRAC là 5.625 ảnh** (stride 10 trên 40 video test), không phải toàn bộ
   56.167 frame. Hoặc ghi đúng con số này trong báo cáo, hoặc chạy lại benchmark với `test_stride=1`.
2. **Thí nghiệm leakage SoICT chưa giữ nguyên recipe:** split gốc train 24.000 iter, split tách camera
   train tối đa 15.000 iter (3/4 run dừng sớm). Tập test cũng khác nhau (681 ảnh ngẫu nhiên so với
   1.000 ảnh của các camera giữ lại). ΔAP vì vậy gộp cả rò rỉ dữ liệu, độ khó của camera giữ lại lẫn
   ngân sách train.
3. **Split tách camera:** test AP cao hơn val AP từ 0,039 đến 0,061 ở cả 4 model, tức camera
   test dễ hơn camera val. Ở split gốc, val và test gần như bằng nhau (chênh 0,012 đến 0,014), khớp với
   giả thuyết frame liền kề nằm lẫn giữa các tập.
4. **Ngưỡng score khi eval:** YOLO26m dùng 0,001, các model khác dùng 0,05. **Khởi tạo:** YOLO26m dùng
   backbone COCO, các model khác dùng backbone ImageNet theo `resolved_config.json`. `HANDOFF.md`
   đang ghi FCOS UA-DETRAC không pretrained: cần kiểm tra lại.
5. YOLO26m có AP lớp `others` trên UA-DETRAC chỉ 0,025, trong khi các model khác 0,21–0,25.
   Lớp này cũng kéo AP tổng của YOLO26m xuống.
6. Mỗi cấu hình chỉ có **1 seed** (42). Val mAP dao động ±0,05 giữa các lần validate, nên chênh
   lệch nhỏ hơn mức đó chưa đủ để xếp hạng.
7. Tốc độ chỉ đo cho split gốc. Run tách camera có cùng kiến trúc và cùng kích thước ảnh với
   `soict_v1`, nên dùng lại số tốc độ đó.
8. **Tốc độ DETR đo trên RTX PRO 6000 Blackwell**, còn 4 model kia đo trên T4: latency, FPS và VRAM
   không so trực tiếp được. Muốn đặt chung một bảng thì phải đo lại cả 5 model trên cùng GPU. GFLOPs của DETR
   đo bị lỗi (`N/A`).
9. DETR UA-DETRAC chỉ đạt AP 0,119 (SoICT 0,450). Run này không có `resolved_config.json` hay
   `run_summary.json`, nên chưa biết cách khởi tạo, iter dừng và best val. Tên thư mục gốc là
   `detr_r50_b32_80k_lab131_20261209_080701`. Eval trên toàn bộ 56.167 frame test cho AP 0,118, gần
   bằng bản stride 10 (0,119): với model này, lấy 1/10 frame không làm lệch kết quả.

## Lưu ý về các run cải tiến xe nhỏ (mục 5.6 trong `summary.md`)

Bảng `t56_small_improvements*` so mỗi run cải tiến với run baseline cùng kiến trúc của `soict_camsplit`
(cùng dataset, cùng 1.000 ảnh test, cùng seed 42, cùng giới hạn 15.000 iter).

| Run | Thay đổi so với baseline (đọc từ `resolved_config.json`) |
| --- | --- |
| Faster R-CNN | anchor preset `small`, loss hộp ROI `giou_nwd` (NWD weight 0,5, C = 12,8, loss weight 2), scale jitter 0,8–1,25 với p = 0,5 |
| RetinaNet | anchor base 16–256 (thay vì 32–512), loss hộp GIoU thay smooth L1, không scale jitter |
| YOLO26m | thêm NWD (weight 0,5, C = 12,8), scale jitter 0,8–1,25 với p = 0,5 |

1. **Mỗi run đổi 2–3 thứ cùng lúc, chưa có ablation**, nên chưa tách được thay đổi nào gây ra chênh lệch.
2. **Xe nhỏ theo ngưỡng COCO (< 32², 2.160 GT) giảm ở cả 3 run:** APs −0,009 đến −0,021, APs50 giảm mạnh
   (Faster R-CNN 0,438 → 0,192, RetinaNet 0,446 → 0,242). ARs100 lại tăng ở Faster R-CNN (+0,056) và RetinaNet (+0,042):
   tìm thêm được xe nhỏ nhưng độ chính xác của các phát hiện nhỏ kém đi. Theo ngưỡng kích thước UA-DETRAC thì
   Faster R-CNN +0,007, YOLO26m +0,022, RetinaNet −0,018.
3. **AP chung:** chỉ YOLO26m tăng (+0,014, nhờ APl +0,039); Faster R-CNN −0,013, RetinaNet −0,022.
   Mọi chênh lệch đều nhỏ hơn mức dao động ±0,05 của val AP (lưu ý 6), lại chỉ có 1 seed: chưa đủ để kết luận cải tiến có hiệu quả.
4. **Ngân sách train không hoàn toàn bằng nhau:** YOLO26m cải tiến chạy hết 15.000 iter, baseline dừng sớm ở 12.000;
   RetinaNet cải tiến 15.000 so với 13.500.
5. **Chi phí:** số tham số và GFLOPs không đổi. Latency của run cải tiến lấy từ `efficiency_benchmark.json` (200 ảnh, T4),
   còn baseline lấy từ benchmark split gốc (`src.cli.compare`). Hai script đo khác nhau, nên latency chỉ để tham khảo.

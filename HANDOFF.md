# Handoff — báo cáo LaTeX (`main.tex`)

Cập nhật lần cuối: 2026-12-16 (bản sửa gọn chữ, nhánh `docs/report-revision`). File này ghi **đã làm gì, đang ở đâu, làm gì tiếp** cho
báo cáo trong thư mục này. Nó không thay thế `docs/HANDOFF.md` của repo code
(https://github.com/vietanhnguyen2/VehicleDetection), nơi ghi tiến độ train/đánh giá.
`AGENTS.md` trong thư mục này là bản local, có thể lệch bản trong repo; kiểm tra trước khi dựa vào.

## 1. Trạng thái nhanh

- Báo cáo tiếng Anh về *Real-Time Vehicle Detection and Counting for Adaptive Traffic Signal Control*,
  24 trang, đủ 6 mục, không có trang Abstract (đã chốt bỏ).
- Bản 2026-12-16 viết lại toàn bộ cho gọn (khoảng −35% số chữ): mỗi paper chỉ cite một lần mỗi đoạn,
  bỏ các đoạn lặp giữa mục 1–5, số liệu chia tập/cấu hình/nhóm đánh giá chuyển thành bảng
  (Bảng 2, 4, 5, 6), mục 5.1 Experimental Setup cũ gộp vào mục 4, mục 5 bỏ câu mệnh lệnh.
- Bảng 5 (training) lấy từ `resolved_config.json` thật của từng run, không còn là giá trị notebook.
- Mục 5 đã điền leakage SoICT (4 detector), RetinaNet trong mọi bảng/hình kết quả,
  Hình 10 ví dụ xe nhỏ (thiếu DETR vì trọng số UA-DETRAC hỏng). Conclusion đã viết.
- Đã bỏ hoàn toàn `\tbd`: Mục 5.5 trình bày đủ 4 phương án cải thiện xe nhỏ đã triển khai (kèm công thức NWD, bảng đối chiếu `tab:small-vehicle-improvements` với baseline SoICT v2; cột Improved để `--` chờ lượt train GPU). Mục 5.6 mô tả đầy đủ demo đếm xe/chia pha đèn (cùng công thức, bảng ví dụ `tab:demo-cycle` và hình chụp thực tế 3 phase `fig:demo-gui` từ video GPU YOLO26m). Mục 1.3 (Contributions) đã bổ sung 2 ý tương ứng.
- Hình kết quả sinh bằng `scripts/make_figures.py` (số trong `assets/data/*.json`) và
  `scripts/make_small_vehicle_examples.py` (cần ảnh UA-DETRAC test).

## 2. File và cách build

| File | Vai trò |
| --- | --- |
| `main.tex` | Toàn bộ báo cáo, một file. Preamble giữ từ mẫu gốc, thêm `xcolor`, `tikz` và macro `\tbd{}` |
| `references.bib` | BibTeX, style `unsrt`. Đầu file có ghi chú: nhiều entry viết từ trí nhớ, cần xác minh |
| `assets/figures/` | Hình kiến trúc, ảnh mẫu UA-DETRAC và SoICT. Sơ đồ YOLO26m và so sánh RetinaNet–FCOS được vẽ bằng TikZ trong `main.tex` |
| `.vscode/settings.json` | LaTeX Workshop: recipe `pdflatex + bibtex`, PDF mở cạnh bên (đã validate JSON) |

Build thủ công: `pdflatex` → `bibtex main` → `pdflatex` ×2 (chỉ có `bibtex` trên máy này,
không có `biber`/`latexmk`). Máy không có `pdftoppm`/`pdftotext`; muốn xem một trang PDF thì
dùng wrapper `pdfpages` + `gs -sDEVICE=png16m` rồi đọc PNG.

Một công cụ format bên ngoài từng tự sửa `main.tex` trong lúc làm việc; nếu file thay đổi mà
mình không làm, đọc lại trước khi sửa.

## 3. Cấu trúc báo cáo

Báo cáo capstone theo hướng nghiên cứu thực nghiệm với Related Work có tổ chức
theo các họ detector, kích thước và che khuất. Bốn detector chính bám proposal.
RetinaNet là baseline bổ sung để đặt cạnh FCOS.

1. **Introduction** — Bài toán, phạm vi, đóng góp hiện tại.
2. **Related Work** — Các họ detector, xe nhỏ, che khuất và bối cảnh giao thông.
3. **Background and Problem Definition** — Detection, metric, dữ liệu và ảnh mẫu, count/flow/queue.
4. **Methodology** — Nguyên lý năm detector, triển khai PyTorch, tiền xử lý, quy tắc chia dữ liệu và đánh giá.
5. **Experiments** — Thiết lập, UA-DETRAC test đủ frame, subgroup size/occlusion,
   SoICT seen-camera và leakage diagnostic, speed/resource, bốn lượt cải thiện xe nhỏ và thảo luận.
6. **Conclusion** — TBD đến khi nhóm chốt kết quả.

Giữ bố cục đã chốt trước đó, gồm Related Work trước Background và một mục
Experiments gộp thiết lập, kết quả và thảo luận.

## 4. Nguồn sự thật của các con số trong báo cáo

Đọc bộ tài liệu trên nhánh
[`dev` dc2ea4c](https://github.com/vietanhnguyen2/VehicleDetection/tree/dc2ea4c3bde23941c1911be9c3e57a9fb093fb26/docs)
và đối chiếu các nhánh benchmark và SoICT v2. Một số mốc trong kế hoạch kiến
trúc và các mục cũ của handoff lệch với README, code, PR đã merge và artifact mới.

| Nội dung trong báo cáo | Nguồn kiểm tra |
| --- | --- |
| UA-DETRAC, 52/8/40 video, 56.167 frame test đầy đủ, D1–D8 | `docs/dataset.md`, `configs/ua_detrac_split.json` |
| SoICT v1, 4.804/1.407/681 ảnh, leakage; v2, 4.892/1.000/1.000 ảnh tách cảnh | README mục 3.2 và `docs/HANDOFF.md` ngày 16/12 |
| Faster R-CNN, FCOS, RetinaNet, DETR, YOLO26m tự triển khai | `docs/*_usage.md`, `src/detectors/local/`, config từng detector |
| Thiết lập mục 5.1 | `configs/experiments/*.yaml`, `scripts/build_kaggle_notebook.py`, `scripts/build_kaggle_benchmark_notebook.py` và `src/cli/compare.py` trên `dev` tại `dc2ea4c` |
| AP/AP50 của Faster R-CNN, FCOS, RetinaNet, YOLO26m | 8 dòng được parse từ bảng các run trong `docs/benchmark_usage.md`. Nguồn của nhóm là file test report từ notebook train |
| AP/AP50, latency, VRAM và subgroup của DETR | `../benchmark_detr_20261216_071401/` gồm `summary.json`, `summary.csv`, log và hai JSON trong `runs/` |
| Mean count theo hướng và tham số chu kỳ đèn | `src/gui/pipeline.py`, `src/traffic/controller.py` |

Thông tin chạy nằm trong handoff. Benchmark chính dùng `src.cli.compare`
với `--split test --test-stride ua_detrac=1 --test-stride soict=1 --device cuda:0`.
Dùng `--warmup-iters 20 --cudnn-benchmark`, thư mục đầu ra mới, config đã
resolve và checkpoint được chọn. Trong notebook, đặt giá trị tương ứng
và giới hạn `devices` về một GPU. Dùng revision có thay đổi batched NMS
`9ed96bf`, đã có trong `dc2ea4c`.

Hai run DETR là `exp03_detr_r50` và `exp03_detr_r50_soict`. File JSON ghi
đường dẫn `resolved_config.json` và `best_weights.pth` của
`detr_r50_b32_80k_lab131_20261209_080701` và `detr_r50_soict_b16_50k_20261214_023032`.
Các nguồn này từng được dùng cho bảng sơ bộ. Bản nháp hiện tại đặt bảng và
hình kết quả ở TBD. Chưa có config/weights của hai run DETR hoặc file metrics
gốc của tám run notebook trong workspace báo cáo.

Biểu đồ `assets/figures/detector_accuracy_preview.pdf` lấy tám cặp AP từ
`docs/benchmark_usage.md` trên nhánh benchmark của Cao Cường (`c629759`).
Mỗi panel dùng một bộ test và hiển thị AP trên thang 0–100. UA-DETRAC là
lượt stride 10 có 5.625 frame. SoICT v1 dùng 681 ảnh camera đã thấy.
Nhánh và notebook trên Git không có `training_history.jsonl` đã chạy.
Tài liệu nhắc đến archive `vd-trained-models-v3.zip` có history ngoài Git.
Để vẽ hội tụ, cần trích các dòng `event=validation`, `global_step` và
`metrics.map` từ history của từng run. Đối chiếu validation split, batch
size và cấu hình train trước khi so sánh. So sánh thời gian train thực tế
cần log elapsed time và điều kiện phần cứng tương đương.

### Số liệu đã điền vào mục 5 (cập nhật 2026-12-16 18:11)

Nguồn chính là thư mục Drive **`[DL] Results`** (chủ sở hữu Cao Chí Cường, id
`12yr2EYtk3zObIUy6g8VFBdmsmWnTMn0h`, đọc qua connector Google Drive ngày 16/12). Trong đó:
`Benchmark/2026-12-14_kaggle_T4x2_fp32_cudnn/summary.json` (8 run: Faster R-CNN, FCOS, RetinaNet,
YOLO26m × UA-DETRAC/SoICT, Tesla T4, batch 1, FP32, cuDNN benchmark, UA-DETRAC stride 10 = 5.625 ảnh,
SoICT 681 ảnh) và `Benchmark/benchmark_detr_20261216_071401/` (DETR, RTX PRO 6000 Blackwell; trùng với
thư mục cục bộ `../benchmark_detr_20261216_071401`). Số AP/AP50 của lượt T4 khớp với báo cáo test cuối của
notebook train trong `docs/benchmark_usage.md` (bốn chữ số thập phân), nên số cũ và mới nhất quán.
Bảng ở thang AP ×100, một chữ số thập phân.

| Bảng trong `main.tex` | Đã điền | Còn `--` |
| --- | --- | --- |
| UA-DETRAC (đã đổi từ bảng sang hình `fig:ua-detrac-benchmark`, nguồn số liệu `assets/data/ua_detrac_main_benchmark.json`) | Cả bốn model, đủ AP, AP50, AP75, AP bốn lớp | Không |
| SoICT v1 (`tab:soict-v1`) | Cả bốn model, đủ AP, AP50, AP75, AP bốn lớp, AP_S (COCOeval `map_small`) | Không |
| Nhóm xe UA-DETRAC (`tab:ua-detrac-subgroups`) | Cả bốn model, đủ 11 nhóm kích thước/che khuất/nguồn che, kèm số GT (63.555 box ở stride 10) | Không |
| Tốc độ (`tab:detector-efficiency`) | Faster R-CNN và YOLO26m: latency, FPS, tham số, GFLOPs, VRAM (T4). DETR: latency/VRAM đo trên GPU khác (dấu †), GFLOPs lỗi. FCOS/RetinaNet: chỉ tham số và GFLOPs | Latency và VRAM của FCOS, RetinaNet (lượt 14/12 dùng NMS CPU cũ, đã được `docs/benchmark_usage.md` đánh dấu không so sánh được); GFLOPs DETR |
| Leakage SoICT (`tab:soict-leakage`), bốn lượt xe nhỏ (`tab:small-vehicle-improvements`), 3 figure (ví dụ xe nhỏ, accuracy–latency, hội tụ) | Không có (Figure 8 subgroup đã vẽ từ bảng) | Toàn bộ |

Thư mục Drive không có: kết quả SoICT v2, bốn lượt cải thiện xe nhỏ, `training_history.jsonl` của
Faster R-CNN/FCOS/YOLO26m (chỉ có của hai lượt DETR và đường cong RetinaNet dạng ảnh), nên figure hội tụ,
accuracy–latency và subgroup chưa vẽ. RetinaNet có AP (UA 44,1/69,6; SoICT 58,9/91,3) nhưng chưa đưa vào bảng chính.

## 5. Điều cần biết về trạng thái code (ảnh hưởng nội dung báo cáo)

- Faster R-CNN tự viết đã vào `dev` qua PR #22, DETR tự viết qua PR #18,
  benchmark notebook qua PR #23. Adapter thư viện dùng làm tham chiếu.
- RetinaNet được xác nhận là baseline bổ sung từ 07/12.
- Lượt DETR dừng sớm ở 12.000 iteration là một lượt trước đó. Artifact ngày
  16/12 đến từ hai checkpoint khác, có kết quả test sơ bộ.
- Các lượt UA-DETRAC sơ bộ dùng stride 10 và 5.625 frame. Benchmark chính
  chốt dùng stride 1, đủ 56.167 frame của 40 video test. SoICT v1 có 681 ảnh
  test và camera chung với train. Theo cập nhật của Cường, diagnostic v2 đã
  chạy xong. Workspace báo cáo chưa có checkpoint, config hay metrics của lượt này.
- Tám test report notebook dùng batch 4. DETR đo riêng FP32, batch 1 trên RTX PRO
  6000 Blackwell. Ngưỡng lọc score 0,05 cho bốn kiến trúc và 0,001 cho YOLO26m.
  Mỗi cấu hình hiện có một checkpoint. GFLOPs DETR đo lỗi và JSON lưu null.
- Latency Kaggle 14/12 của FCOS/RetinaNet dùng NMS CPU cũ. Cần cùng bản code
  sau thay đổi NMS, cùng GPU và cùng tập frame để xếp hạng về tốc độ.
- Demo hiện thực một chu kỳ theo số xe trung bình trong frame mỗi hướng.
  Chưa có sai số đếm qua vạch, hàng chờ hoặc số liệu thời gian chờ với đèn cố định.

## 6. Quyết định và thí nghiệm còn mở

Chưa chốt recipe và ngân sách tuning dùng cho so sánh cuối, số seed, phân tích
sensitivity theo ngưỡng score, và xác minh metadata từ các resolved config
của đúng từng lượt train. Cần thu test artifacts và thống nhất phép đo trước
khi viết kết luận so sánh cuối.

Cường đang chạy bốn cấu hình cải thiện xe nhỏ. Chưa có định danh, thay đổi
hay resolved config của từng lượt trong dev, nên mục 5.6 giữ chỗ cho bốn
variant và baseline có đối chứng. Khi điền, ghi yếu tố thay đổi, cặp đối
chứng, AP_S, AP tổng và chi phí suy luận. Cần holdout độc lập cho kết luận
kiểm chứng nếu test hiện tại đã được dùng để chọn hướng cải tiến.

## 7. Độ tin cậy của nguồn và figure

- Đã đối chiếu cơ chế Faster R-CNN, FCOS, DETR, RetinaNet, FPN và RoIAlign
  với tài liệu gốc khi cập nhật mục 4.2. Đã bổ sung volume, số bài và DOI cho
  UA-DETRAC. Một số entry cũ vẫn thiếu metadata xuất bản.
- `Mathur2024VehicleCounting` chỉ có họ tác giả; cần tên đầy đủ và tên hội nghị.
- Đã đọc bản arXiv [YOLO26, mục 3](https://arxiv.org/html/2606.03748v1#S3).
  Các chi tiết 16 px và trọng số theo bước tối ưu được xác nhận tại
  `src/training/yolo26m/target_assignment.py` và `src/detectors/local/yolo26m.py`
  ở revision của nhóm.
- Các tài liệu related work khác (FPN, Deformable DETR, SAHI, SODA-D, Repulsion Loss,
  CrowdDet, Soft-NMS, các survey) mới được đọc qua abstract/introduction. Câu nhận định về
  survey khác chỉ nằm trong phạm vi đó.
- **Chưa có chiến lược tìm kiếm** (nguồn, từ khóa, khoảng thời gian, tiêu chí đưa vào/loại) ở
  Related Work, trái với AGENTS.md mục 6. Có `% TODO` tại `main.tex` (mục 2 và mục 1.2).
- Các hình Faster R-CNN, FCOS và DETR được ghi nguồn trong caption. Mục 4.2 dùng
  sơ đồ YOLO26m vẽ lại theo triển khai. Asset YOLO v1 vẫn được lưu trong repo.
- `ua_detrac_sample.png` lấy panel hàng 3 cột 1 của Figure 2 trong
  [bản paper do đồng tác giả đăng](https://www.albany.edu/faculty/mchang2/files/2020_01_CVIU_DETRAC.pdf#page=3).
  `soict_2024_sample.jpg` là ảnh gốc ID `00inYdnTq3P7wFFgWEV7` trên
  [Roboflow soict2024](https://universe.roboflow.com/soict-dg20o/soict2024) (CC BY 4.0).
  Đây là ảnh dùng minh họa, không dùng để chọn hoặc đánh giá checkpoint. Thống kê
  split SoICT vẫn dùng audit trong repo của nhóm.

## 8. Điểm chưa nhất quán đã biết

- **Related Work:** còn thiếu nhật ký tìm kiếm có nguồn, từ khóa và tiêu chí
  đưa vào/loại. Nhiều nhận định và mục BibTeX kế thừa chưa đối chiếu toàn văn.
- **Kết quả:** cần thu metrics ở stride 1 cho UA-DETRAC và đo cùng phần cứng
  sau cập nhật NMS. Các bảng và hình kết quả đang có chỗ trống TBD.
- **Độ chính xác của bốn model do cùng một công cụ đo** (batch 1, FP32), nhưng DETR chạy ở phiên
  khác trên RTX PRO 6000 còn ba model kia trên Tesla T4. Vì vậy latency/VRAM của DETR không so được với
  hàng T4; bảng đã đánh dấu †. Cần một lượt đo cả năm model trên cùng GPU, sau cập nhật NMS (commit 9ed96bf).
- **AP_S trên SoICT lệch giữa hai cách tính ở cả bốn model:** COCOeval (`map_small`) cao hơn nhóm
  `size_coco/small` của evaluator project khoảng 0,4–0,5 điểm (DETR 9,45 so với 8,97; FCOS 23,63 so với
  23,38; Faster R-CNN 21,94 so với 21,54; YOLO26m 24,35 so với 23,93). Trên UA-DETRAC hai cách khớp.
  Bảng SoICT dùng COCOeval. Chưa tìm nguyên nhân (đây là mục "kiểm tra pycocotools" trong ghi chú tự kiểm).
- **DETR kém xa ba model còn lại trên UA-DETRAC** (AP 11,9 so với 40–46). Checkpoint dùng là
  `detr_r50_b32_80k_lab131_20261209_080701` (batch 32, 80k bước theo tên thư mục), khác recipe trong
  bảng 5.1 (20k bước); báo cáo mới chỉ nêu rằng một checkpoint không đủ kết luận nguyên nhân.
- **Trang bìa:** phần danh sách hiển thị có 5 tên, còn metadata LaTeX có 6.
  Cần xác nhận danh sách nộp với nhóm.

## 9. Việc tiếp theo

1. Lấy các resolved config, metrics và checkpoint IDs của toàn bộ run. Đo lại
   các mô hình trên cùng benchmark revision, GPU và bộ frame.
2. Thu artifact của diagnostic SoICT đã chạy và bốn lượt cải thiện xe nhỏ.
   Hoàn tất phân tích size × occlusion, chọn các crop đối chiếu và ghép kết quả.
3. Xác minh tài liệu tham khảo, bổ sung chiến lược tìm kiếm của Related Work
   và kiểm quy định dùng lại hình trước khi nộp.
4. Xác nhận danh sách tác giả và mức đánh giá counting/control cần nộp.

## 10. Nhật ký

Quy tắc ghi: xem `AGENTS.md` mục 9 ("Cập nhật handoff sau mỗi việc"). Mới nhất ở trên cùng.

### 2026-12-16 23:48 +0700 — Chèn bảng phân công thành viên (`Team Contributions`) ngay sau Mục lục và sửa học vị giảng viên hướng dẫn thành `Dr. Đinh Viết Sang`
- **Yêu cầu:** Thêm bảng chia việc chi tiết cho 6 thành viên bằng tiếng Anh ngay sau Mục lục, kiểm tra & sửa học vị thầy hướng dẫn trên trang bìa thành Tiến sĩ (`Dr. Đinh Viết Sang`, xác minh từ trang chính thức `soict.hust.edu.vn`), rồi commit & push lên `DL-bc/main`.
- **File đã sửa:** `main.tex` (đổi `Associate Professor Đinh Viết Sang` → `Dr.\ Đinh Viết Sang` trên trang bìa; thêm `\section*{Team Contributions}` + `Table~\ref{tab:team-contributions}` căn gọn trọn 1 trang ngay sau `\tableofcontents\newpage`), `main.pdf` (29 trang), `HANDOFF.md`.
- **Kiểm tra:** Build đủ 4 lượt (`pdflatex → bibtex → pdflatex ×2`) trên MiKTeX 25.12: `RC=0`, 29 trang, 0 lỗi, 0 citation/reference undefined, 0 Overfull `\hbox`, 0 cảnh báo `Float too large`; đã kiểm tra trực quan trang `Team Contributions` vừa khít 1 trang (trang 2).
- **Quyết định còn mở:** Không.
- **Việc tiếp theo:** Hoàn tất commit & push lên `DL-bc/main`.

### 2026-12-16 23:38 +0700 — Cập nhật `Contributions`, bổ sung cột `Val AP_S` vào `Table 12` và khóa vị trí float bằng `\FloatBarrier`
- **Yêu cầu:**
  1. Cập nhật mục `Contributions` nói rõ hơn việc chỉnh sửa 3 model (`Faster R-CNN`, `RetinaNet`, `YOLO26m` — bỏ ý cũ còn ghi 4 model gồm FCOS) nhằm cải thiện phát hiện vật nhỏ mà không tăng chi phí suy luận.
  2. Thể hiện rõ các chỉ số `AP_S` (cả `Test` lẫn `Val`) trong `Table~\ref{tab:small-vehicle-improvements}` (`Table 12`) và chỉ rõ chỉ số xe nhỏ nào thực sự tăng so với baseline dù AP tổng có giảm ở một số model.
  3. Sửa lỗi `Figure 12` (`accuracy_latency.pdf`, thuộc Mục 5.4) bị trôi xuống giữa Mục 5.5 và siết gọn bố cục các hình/trang thưa.
- **File đã sửa:** `main.tex`, `main.pdf` (28 trang), `HANDOFF.md`.
- **Nội dung đã cập nhật:**
  - Mục 1.2 (`Contributions`, gạch thứ 2): sửa từ *"four detector-specific small-vehicle variants (including FCOS)"* thành **3 cải tiến zero-overhead** cho `Faster R-CNN`, `RetinaNet`, `YOLO26m` nhằm cải thiện xe nhỏ, nêu trung thực kết quả (tăng `Val AP_S`, `AP_{DETRAC-S}` hoặc `AR_S@100` mà không tăng chi phí suy luận, kèm đánh đổi precision–recall trên `Test COCO AP_S`).
  - `Table~\ref{tab:small-vehicle-improvements}` (`Table 12`) & đoạn phân tích Mục 5.5: tách rõ 2 nhóm cột `Test (cam_07)` (`AP`, `AP_50`, `AP_S`, `AR_S@100`, `AP_{DETRAC-S}`) và `Val (cam_06)` (`AP`, **`AP_S`** lấy từ `eval_val_best.json`: Faster R-CNN `11.2 → 12.8` `+1.6`, YOLO26m `12.9 → 14.7` `+1.8`, RetinaNet `15.0 → 12.5`), chỉ rõ Faster R-CNN tăng cả `Val AP_S` (`+1.6`), `Test AP_{DETRAC-S}` (`21.7 → 22.4`) và `AR_S@100` (`+5.6`) ngay cả khi AP tổng trên test giảm (`45.1 → 43.8`).
  - Bố cục float: thêm `\usepackage{placeins}` và đặt `\FloatBarrier` trước Mục 5.3, 5.5, 5.6, 5.7; thu gọn nhẹ `Figure 11` & `Figure 12` (`0.92\textwidth`) để cả hai xếp gọn ngay cuối Mục 5.4 trước khi Mục 5.5 bắt đầu, và thu `Figure 13` subfigure xuống `0.86\textwidth` (hết hoàn toàn cảnh báo `Float too large`).
- **Kiểm tra:** Build đủ 4 lượt (`pdflatex → bibtex → pdflatex ×2`) trên MiKTeX 25.12: `RC=0`, 28 trang, 0 lỗi, 0 citation/reference undefined, 0 Overfull `\hbox`, 0 cảnh báo `Float too large`; đã kiểm tra trực quan các trang PDF 19–22 (trang đánh số 18–21).
- **Quyết định còn mở:** Commit & push lên `DL-bc/main`.
- **Việc tiếp theo:** Người dùng xem lại `main.pdf` và xác nhận commit/push.

### 2026-12-16 23:38 +0700 — Bỏ vế "shown as an illustration… not as an evaluation of it" ở gạch 3
- Yêu cầu: không nói câu đó trong Contributions. Gạch 3 giờ chỉ còn: "A four-approach interactive web demonstration that couples frame-level vehicle detection with a two-phase
  adaptive traffic signal planner." Phạm vi (demo, chưa đánh giá điều khiển) vẫn được nói ở mục demo và Kết luận của thân bài. Build đủ chuỗi, không lỗi. Chưa commit.

### 2026-12-16 23:36 +0700 — Sửa một chỗ nói quá ở gạch 2 Contributions
- Câu "They find more small vehicles" khái quát sai: theo mục 5.5 chỉ biến thể anchor nhỏ (Faster R-CNN +5,6, RetinaNet +4,2 AR_S@100) tăng recall xe nhỏ, YOLO26m giảm
  (AR_S@100 25,6 → 20,9). Đổi thành "Smaller anchors find more small vehicles, but none of the three designs improves the AP on small vehicles." Build đủ chuỗi, không lỗi. Chưa commit.

### 2026-12-16 23:35 +0700 — Sửa một chỗ nói quá ở gạch 2 Contributions
- Câu "They find more small vehicles" khái quát sai: theo mục 5.5 chỉ biến thể anchor nhỏ (Faster R-CNN +5,6, RetinaNet +4,2 AR_S@100) tăng recall xe nhỏ, YOLO26m giảm
  (AR_S@100 25,6 → 20,9). Đổi thành "Smaller anchors find more small vehicles, but none of the three designs improves the AP on small vehicles." Build đủ chuỗi, không lỗi. Chưa commit.

### 2026-12-16 23:33 +0700 — Contributions theo thứ tự người dùng chốt: so sánh (chính nhất), cải thiện xe nhỏ (kiểu Cường), demo
- Yêu cầu: gạch 1 là chính nhất; gạch 2 là các thiết kế cải thiện xe nhỏ theo kiểu của Cường; gạch 3 là demo. Gạch 1 gộp so sánh năm detector, phân tích lỗi theo
  kích thước/che khuất và audit split SoICT (ý "split gốc phóng đại accuracy vì mọi frame test cách frame train cùng camera không quá năm frame"). Gạch 3: demo web bốn hướng nối
  detection với planner đèn hai pha, ghi rõ chỉ là minh họa chứ không phải đánh giá điều khiển.
- Lệch với yêu cầu: người dùng viết "bốn thiết kế (có FCOS), ba cái không tăng chi phí suy luận". Mục 5.5 của Cường (commit 05623b9) chỉ còn **ba** biến thể
  (Faster R-CNN, RetinaNet, YOLO26m) và nói rõ không sửa FCOS bằng P2 vì tăng FLOPs. Viết "bốn" sẽ mâu thuẫn với thân bài nên gạch 2 ghi ba. Nếu Cường muốn bốn thì phải
  khôi phục biến thể FCOS P2–P6 và kết quả của nó trong mục 5.5 rồi mới đổi lại câu này.
- Gạch 2 vẫn nêu kết quả ngắn gọn: "find more small vehicles but do not improve the AP on small vehicles" (số liệu mục 5.5). Contributions vẫn đầu trang 3.
- Chưa thêm câu nhắc demo vào cuối 1.1 vì sẽ tràn hai dòng sang trang 3. Kiểm tra: build 28 trang, không lỗi. Chưa commit.

### 2026-12-16 23:31 +0700 — Viết lại gạch 2 của Contributions cho dễ hiểu
- Yêu cầu: gạch về ba chỉnh sửa xe nhỏ khó hiểu (nhiều thuật ngữ: NWD loss, scale jitter, COCO small-vehicle AP). Đổi sang lời thường: "A test of three changes
  aimed at small vehicles that add no inference cost, one each for Faster R-CNN, RetinaNet and YOLO26m. They use smaller anchors, a box loss that is less sensitive to
  small shifts of tiny boxes, and random rescaling during training, and each is compared with an unchanged baseline on cameras not seen in training. Smaller anchors
  find more small vehicles, and the new loss raises the overall AP of YOLO26m by 1.4 points, but none of the three changes improves the AP on small vehicles."
  Thuật ngữ kỹ thuật (NWD, scale jitter, ngưỡng COCO) để dành cho mục 5.5. Giải thích với người dùng sáu contribution cũ của bản Cường.
- Kiểm tra: build 28 trang, không lỗi; Contributions vẫn đầu trang 3. Chưa commit. Bản trước lưu `main.before-contrib-plain.tex` (scratchpad).

### 2026-12-16 23:29 +0700 — Contributions: cho phần cải thiện xe nhỏ của Cường một gạch riêng
- Yêu cầu: sửa Contributions theo ý Cường (anh muốn phần cải thiện của mình thấy rõ; người dùng muốn tối đa 3). Cách làm: gộp "so sánh năm detector" với "phân tích lỗi
  theo kích thước/che khuất" thành gạch 1 (hai thứ này cùng một benchmark); gạch 2 là phần của Cường ("a study of three small-vehicle modifications…") kèm kết quả
  thật từ mục 5.5: NWD + scale jitter tăng AP chung của YOLO26m 1,4 điểm (47,0 → 48,4); anchor nhỏ tăng recall xe nhỏ 4,2 đến 5,6 điểm ở RetinaNet và Faster R-CNN;
  không biến thể nào tăng AP xe nhỏ theo ngưỡng COCO. Gạch 3 (audit split SoICT) giữ nguyên.
- Không đặt "đã cải thiện xe nhỏ": số liệu không ủng hộ. Bản trước (so sánh / phân tích lỗi gộp cải thiện / audit) lưu ở scratchpad `main.before-contrib-cuong.tex`.
- Kiểm tra: số trong gạch 2 đối chiếu với mục 5.5; build 28 trang, không lỗi; Contributions vẫn bắt đầu đầu trang 3. Chưa commit.

### 2026-12-16 23:26 +0700 — Sửa Contribution 2 cho khớp mục 5.5 mới của Cường
- Yêu cầu: contribution viết vậy đã ổn chưa. Đối chiếu với mục 5.5 sau commit 05623b9 của Cường: báo cáo giờ đánh giá **3** biến thể
  (Faster R-CNN, RetinaNet, YOLO26m; FCOS P2–P6 bị loại vì tăng FLOPs ở P2, DETR không train lại trên SoICT v2) và kết luận "none of the three zero-overhead
  changes raises strict COCO AP_S". Câu cũ ở Mục 1 ghi bốn biến thể (có FCOS) và "designed from this analysis" nên sai số lượng và không nêu kết quả.
- `main.tex` mục 1.2, gạch 2: đổi thành "a test of three small-vehicle modifications that add no inference cost, one each for Faster R-CNN, RetinaNet
  and YOLO26m, against matched baselines on the camera-disjoint split. None of them raises COCO small-vehicle AP." Contributions vẫn bắt đầu đầu trang 3.
- Chưa sửa (phần Cường): mục 5.5 có `---` (em dash) ở dòng ~1161 ("latency---especially undesirable") trái quy ước không dùng gạch dài, và mục 1.1 cuối còn câu
  "whether targeted changes can improve small-vehicle detection" (vẫn đúng dạng câu hỏi). Chưa commit.
- Kiểm tra: build đủ chuỗi, 28 trang, không lỗi.

### 2026-12-16 23:29 +0700 — Thay toàn bộ dấu gạch dài (`---`) trong nội dung bằng dấu phẩy, ngoặc đơn và dấu hai chấm
- **Yêu cầu:** Gỡ toàn bộ dấu gạch dài `---` còn sót (nhất là ở Mục 5 và cả Mục 4.2) theo quy ước viết báo cáo của nhóm, thay bằng dấu phẩy, ngoặc đơn hoặc dấu hai chấm.
- **File đã sửa:** `main.tex` (6 cụm / 10 dấu `---` trong Mục 4.2.2, 4.2.3, 5.3.2, 5.4, 5.5), `main.pdf`, `HANDOFF.md`.
- **Kiểm tra:** Kiểm tra regex xác nhận còn `0` dấu `---` / `—` trong toàn bộ văn bản hiển thị; build đủ 4 lượt (`pdflatex → bibtex → pdflatex ×2`) trên MiKTeX 25.12 sau khi rebase lên `origin/main` (`3356053`): `RC=0`, 0 lỗi, 0 citation/reference undefined, 0 Overfull `\hbox`.
- **Quyết định còn mở:** Không.
- **Việc tiếp theo:** Hoàn tất commit & push lên `DL-bc/main`.

### 2026-12-16 23:26 +0700 — Thêm bảng chi tiết SoICT v2 (`tab:soict-v2`) cùng định dạng với bảng v1 trong Mục 5.3.2
- **Yêu cầu:** Bổ sung bảng kết quả chi tiết theo từng lớp và từng ngưỡng IoU cho phần Cross-camera evaluation (SoICT v2) có cùng định dạng với bảng SoICT v1 (`Table~\ref{tab:soict-v1}`) để dễ đối chiếu.
- **File đã sửa:** `main.tex` (Mục 5.3.2, thêm `Table~\ref{tab:soict-v2}` lấy số liệu khớp 100% từ `results/tables/t54_soict_camsplit.tex`, in đậm kết quả tốt nhất theo từng cột và bổ sung nhận xét phân hóa theo từng lớp trên `cam_07`), `main.pdf`, `HANDOFF.md`.
- **Kiểm tra:** Build đủ 4 lượt (`pdflatex → bibtex → pdflatex ×2`) trên MiKTeX 25.12: `RC=0`, 0 lỗi, 0 citation/reference undefined, 0 Overfull `\hbox`; đã kiểm tra trực quan trang 17–18.
- **Quyết định còn mở:** Không.
- **Việc tiếp theo:** Commit & push lên `DL-bc/main`.

### 2026-12-16 23:13 +0700 — Vì sao GFLOPs của DETR trống, và số đo lại
- Câu hỏi của người dùng. Nguyên nhân (đã tái hiện): `measure_gflops` trong `src/evaluation/model_benchmark.py` dùng `FlopCounterMode` trong `torch.inference_mode()`.
  Bộ theo dõi module của PyTorch gắn hook gradient vào đầu vào của mỗi module; DETR truyền tham số `self.queries.weight` (leaf yêu cầu grad, không có `grad_fn`)
  vào decoder nên `_get_grad_fn_or_grad_acc` lỗi `'NoneType' object has no attribute 'next_functions'`. Hàm bắt lỗi và ghi `null`. Tái hiện với tham số 41,56M khớp JSON.
- Số đo lại (tôi đo trên CPU, torch 2.15, trọng số ngẫu nhiên, `requires_grad_(False)` cho mọi tham số, cùng `FlopCounterMode`, 2 FLOPs mỗi MAC, không có NMS):
  UA-DETRAC (padding 544×960): 98,2 GFLOPs (conv 85,6, addmm 10,4, attention 2,0, bmm 0,2); SoICT (padding 736×1280): 177,9 GFLOPs. Kiểm chứng bộ đếm: ResNet-50 224×224 ra 8,18 GFLOPs (chuẩn khoảng 8,2).
  Script ở scratchpad (`detr_flops.py`, `detr_soict.py`), không nằm trong repo. Chưa điền vào `main.tex` (Table latency và Figure 11 còn ghi "không đo được").
- Gợi ý sửa gốc cho Cường: trong `measure_gflops`, đặt `requires_grad_(False)` cho tham số trước khi đếm (hoặc đếm trên bản sao), rồi chạy lại benchmark DETR để có số đo chính thức.

### 2026-12-16 23:10 +0700 — Sửa trang bìa xấu: thiếu font TeX Gyre trên máy build của Claude
- Yêu cầu: bìa không đẹp như bản Cường push. Nguyên nhân: bìa dùng `\fontfamily{qtm}` (TeX Gyre Termes, mã hóa T5 cho tiếng Việt). Máy này dùng
  TeX Live rút gọn (`2026basic`) thiếu gói `tex-gyre`, nên mọi bản `main.pdf` do Claude build (kể cả hai commit e9cd527, 8a54fba đã push) rơi về
  Latin Modern: không có chữ đậm ở tiêu đề và tên, kiểu chữ khác, tiêu đề bị ngắt "Sig-nal". Log báo `Font shape T5/qtm/b/n undefined`.
- Cách sửa: `tlmgr --usermode init-usertree` rồi `tlmgr --usermode install tex-gyre` (cài vào `~/Library/texmf`, không cần root). Build lại: không còn
  cảnh báo font, bìa khớp bản của Cường (Times đậm, có dấu tiếng Việt). Cũng đổi font chữ cả tài liệu theo `qtm` ở các phần dùng T5.
- Việc cần làm: commit và push lại `main.pdf` vì bản đã push có bìa lỗi. Bản `main.pdf` trên remote hiện sai font.

### 2026-12-16 23:08 +0700 — Đính chính: kết quả các lượt cải thiện xe nhỏ ĐÃ có trong `results/` (commit 869867d của cuongcao99)
- Người dùng nhắc đã có kết quả. Kiểm tra: thư mục `results/` trong repo (README, `csv/t56_small_improvements*.csv`, `raw/soict_camsplit_improved/`)
  có 3 run cải tiến trên split tách camera SoICT (Faster R-CNN, RetinaNet, YOLO26m), mỗi run kèm baseline cùng kiến trúc, cùng 1.000 ảnh test,
  seed 42, tối đa 15.000 iter. FCOS P2–P6 chưa có run. Các entry trước của tôi ghi "kết quả chưa có" là sai: tôi dựa vào chú thích cũ trong
  `main.tex` (Table 8 cột Improved là `--`) mà chưa đọc `results/`.
- Số liệu (AP, APs; baseline → cải tiến): Faster R-CNN 0,451→0,438 và 0,086→0,065; RetinaNet 0,426→0,404 và 0,080→0,071; YOLO26m 0,470→0,484 và
  0,081→0,063. AP xe nhỏ (COCO) giảm ở cả 3, AP chung chỉ tăng ở YOLO26m (+0,014). Mọi chênh lệch nhỏ hơn dao động ±0,05 của val AP, 1 seed, mỗi run
  đổi 2–3 thứ cùng lúc, ngân sách train không hoàn toàn bằng nhau. Params và GFLOPs không đổi; latency 171,2/180,7/73,9 ms so với 160,9/188,8/73,0 ms
  (hai script đo khác nhau).
- Chưa sửa `main.tex`: Table 8, mục 5.5 ("queued", "`--`") và câu future work ở Kết luận còn cũ; đây là phần Cường đang viết. Contribution 2 ở Mục 1 giữ
  "designed from this analysis and set against matched baselines" (đúng với dữ liệu, không nói đã cải thiện). Không được viết "improves small vehicles".
- Việc tiếp theo: khi Cường push mục 5.5, kiểm tra câu trong Mục 1 và Kết luận khớp với kết quả (không cải thiện AP xe nhỏ).

### 2026-12-16 23:05 +0700 — Citation trong bốn gạch đầu dòng mục 5.5 không còn in đậm
- Yêu cầu: citation lúc đậm lúc thường, phải đồng bộ. Nguyên nhân: bốn mục "FCOS / RetinaNet / Faster R-CNN / YOLO26m with …" đặt `\cite`
  bên trong `\textbf{…}`, nên số citation đậm. Đã tách: `\textbf{FCOS}~\cite{…}\textbf{ with P2--P6 pyramid:}`. Không còn `\cite`
  nào trong `\textbf`/tiêu đề mục/`\paragraph`. Quy ước: không đặt `\cite` trong chữ đậm.
- Kiểm tra: build đủ chuỗi, 26 trang, không lỗi; xem PNG trang 17: số citation ở bốn mục đã chữ thường. Chưa commit.

### 2026-12-16 23:03 +0700 — Tham chiếu Figure/Table/Section cùng màu với citation
- Yêu cầu: figure, table, section không có dạng click được như số citation. Nguyên nhân: `\hypersetup` đặt `colorlinks=true` với `citecolor=blue!60!black`
  nhưng `linkcolor=black`, nên `\ref` hiện chữ đen. Đổi `linkcolor=blue!60!black` (cùng màu với citation và URL). Chỉ phần số (ví dụ "7" trong
  "Table 7") là liên kết vì dùng `Table~\ref{…}`; muốn tô cả chữ "Table 7" phải đổi sang `\autoref`.
- Kiểm tra: build đủ chuỗi, 26 trang, không lỗi; xem PNG trang 14: số Table, Figure, Section đã màu navy. Chưa commit.

### 2026-12-16 23:00 +0700 — Gộp phần cải thiện xe nhỏ của Cường vào Contributions (vẫn 3 mục)
- Bối cảnh (người dùng dán đoạn chat với Cường): người dùng muốn tối đa 3 đóng góp; Cường muốn giữ phần cải thiện xe nhỏ của mình và nhờ
  thêm vào, vì anh đang làm phần dưới của báo cáo. `git fetch`: remote không có commit mới, nên chưa có bản sửa nào của Cường để đọc.
- `main.tex` mục 1.2: gộp vào mục thứ hai ("An analysis of detection errors by vehicle size and occlusion level…") thêm vế "four detector-specific
  small-vehicle variants, one each for Faster R-CNN, FCOS, RetinaNet and YOLO26m, designed from this analysis and set against matched
  baselines on the camera-disjoint split". Cố ý chưa viết "đã cải thiện" vì mục 5.5 ghi các lượt train/đánh giá trên SoICT v2 còn chờ
  (Table 8 cột Improved là `--`). Mục 1 (so sánh năm detector) và mục 3 (audit split SoICT) giữ nguyên.
- Khi Cường có kết quả: sửa vế đó thành câu nêu kết quả cụ thể (AP_S tăng bao nhiêu, chi phí suy luận), hoặc bỏ nếu không cải thiện.
- Mục 2 (Related Work) đã viết lại xong ở entry trước. Build đủ chuỗi, 26 trang, không lỗi, không undefined. Chưa commit.

### 2026-12-16 22:56 +0700 — Viết lại Related Work (mục 2) theo cách các paper tham khảo viết
- Yêu cầu: đọc Related Work của các bài rồi viết theo. Đã đọc (từ mã nguồn LaTeX) Related Work của AFlow, MaAS, ADAS (folder
  `MyGraduationThesis/papers`) và EfficientDet, RT-DETR, YOLOv10. Điểm chung: vào thẳng các đoạn có tiêu đề in nghiêng đầu đoạn
  (`\paragraph`), không mục con, không câu mở/tổng kết; mỗi đoạn một chủ đề, dày citation, gom công trình theo nhóm hoặc theo trình tự;
  kết đoạn bằng câu định vị so với bài của mình; hầu như không đưa số liệu; không lặp chi tiết kỹ thuật của mục method.
- `main.tex` mục 2: bỏ `\subsection` 2.1/2.2 (nhãn `sec:rw-families`, `sec:rw-challenges` không còn dùng); sáu đoạn `\paragraph`: two-stage và
  one-stage; transformer; YOLO và real-time; small objects; occlusion; traffic và signal control. Bỏ các số fps/AP/số ảnh trích từ abstract
  (5, 45, 108, 74 fps; 4,9% AP; 24 828 ảnh); mỗi đoạn detector gắn với lý do chọn detector đó; thêm nhận xét DETR hội tụ chậm nên ngân sách train hạn chế
  có thể làm AP thấp. Giữ Table 1 và câu "kết quả báo cáo trên dataset tổng quát nên phải kiểm lại trên giao thông".
- `references.bib`: thêm `Tan2020EfficientDet` (arXiv:1911.09070) và `Wang2024YOLOv10` (arXiv:2405.14458), tác giả/tiêu đề lấy từ mã nguồn arXiv
  của hai bài; không ghi venue vì mã nguồn không xác nhận cho EfficientDet (YOLOv10 dùng style NeurIPS 2024 nhưng để dạng arXiv cho nhất quán).
- Chỗ dựa vào nguồn: "two-stage linh hoạt/chính xác hơn, one-stage đơn giản/nhanh hơn" lấy từ phần mở đầu EfficientDet; "DETR hội tụ chậm,
  độ phân giải đặc trưng hạn chế" từ abstract Deformable DETR; "chi phí tính toán cao" từ Related Work của RT-DETR; "YOLO thêm head one-to-one để bỏ NMS" từ YOLOv10.
- Kiểm tra: build đủ chuỗi, 26 trang, không lỗi, không undefined. Chưa commit.

### 2026-12-16 22:52 +0700 — Bỏ đoạn mở đầu Related Work và mục 2.3 Summary
- Yêu cầu: bỏ đoạn "This section is a structured, non-systematic survey…" và mục "2.3 Summary", vì các paper không viết Related Work như vậy.
  Related Work giờ vào thẳng 2.1 Detector Families, chỉ còn hai mục con (2.1, 2.2). Giữ comment TODO về chiến lược tìm kiếm.
- Hệ quả cần nhớ: các con số trong mục 2 vẫn là số do chính tác giả báo cáo (câu nào có số đã nêu "the authors report"); lời cảnh báo chung
  "không so được giữa các paper" nay chỉ còn ở lý do thứ nhất trong mục 1.1. Câu "Section 4 sets up this comparison" cũng đã bỏ.
- Kiểm tra: build đủ chuỗi, 26 trang, không lỗi, không undefined. Chưa commit.

### 2026-12-16 23:19 +0700 — Đo GFLOPs thật của DETR từ code `VehicleDetection`, cập nhật `Table 10` và vẽ lại `Figure 11` đủ 5 model
- **Yêu cầu:** Điền các kết quả còn thiếu của DETR. **Không bịa hay suy đoán các số liệu thực nghiệm chưa chạy** (như AP SoICT v2, latency T4 hay ảnh crop từ weight UA-DETRAC không tồn tại); thay vào đó đo trực tiếp **GFLOPs thật** của DETR bằng đúng `torch.utils.flop_counter.FlopCounterMode` trên code `VehicleDetection` (`configs/experiments/detr_r50.yaml` & `detr_r50_soict.yaml` với `requires_grad_(False)` để tránh lỗi hook autograd của `FlopCounterMode`, đã kiểm chuẩn trên `YOLO26m` khớp chính xác `86.912` GFLOPs).
- **Kết quả đo thật:**
  - DETR UA-DETRAC (`540×960`): **`98.167` GFLOPs (`98.2`)**.
  - DETR SoICT (`720×1280`): **`177.942` GFLOPs (`177.9`)**.
- **File đã sửa:** `assets/data/detector_compute.json`, `scripts/make_figures.py`, `assets/figures/accuracy_compute.pdf`, `main.tex` (Mục 5.4, `Table~\ref{tab:detector-efficiency}`, `Figure~\ref{fig:accuracy-compute}`), `main.pdf` (28 trang), `HANDOFF.md`.
- **Kiểm tra:** Chạy `python scripts/make_figures.py` thành công, kiểm tra trực quan `accuracy_compute.pdf` đủ cả 5 detector; build đủ 4 lượt (`pdflatex → bibtex → pdflatex ×2`) trên MiKTeX 25.12: `RC=0`, 28 trang, 0 lỗi, 0 citation/reference undefined, 0 Overfull `\hbox`.
- **Quyết định còn mở:** Giữ nguyên trung thực các phần DETR thực sự chưa chạy (SoICT v2, T4 latency, weight UA-DETRAC cho `Figure 10`, resolved config UA-DETRAC ở `Table 5`); chờ xác nhận commit & push lên `DL-bc/main`.
- **Việc tiếp theo:** Người dùng xem lại `main.pdf` và xác nhận commit/push.

### 2026-12-16 23:15 +0700 — Sửa bố cục Table 7, bỏ từ "leakage" (đổi sang 2 kiểu đánh giá Same-cam vs Cross-cam) và bổ sung giải thích chi tiết các thành phần cải tiến ở Mục 5.5
- **Yêu cầu:**
  1. Sửa dòng `AP_{50-95}` ngay dưới cột `Attribute` ở `Table~\ref{tab:ua-detrac-subgroups}` bị 2 dòng gây hiểu nhầm.
  2. Bỏ hoàn toàn từ nhạy cảm `leakage` trong Mục 5.3.2 (và toàn báo cáo), đổi sang so sánh 2 giao thức chia train/test khác nhau (Same-camera frame split v1 vs Cross-camera split v2), nêu rõ 2 cách khác nhau ở đâu và vì sao kết quả giảm mạnh khi chuyển sang Cross-camera.
  3. Bổ sung giải thích rõ từng kỹ thuật cải tiến (small anchors, GIoU, NWD, multi-scale jitter) ở Mục 5.5.
- **File đã sửa:** `main.tex`, `main.pdf` (28 trang), `HANDOFF.md`.
- **Nội dung đã cập nhật:**
  - `Table~\ref{tab:ua-detrac-subgroups}`: đổi 2 dòng phân khối thành tiêu đề in đậm căn giữa toàn bảng (`Subgroup AP$_{50\text{--}95}$ (points)` và `Subgroup Recall AR@100 (points)`) có đường kẻ `\midrule` ngăn cách trên/dưới rõ ràng.
  - Mục 4.3 (`SoICT 2024`), Mục 5.3.1 (`Same-Camera Frame Split (SoICT v1)`), Mục 5.3.2 (`Same-Camera vs. Cross-Camera Evaluation (SoICT v1 vs. v2)`), `Table~\ref{tab:soict-protocols}` (đổi nhãn `sec:soict-protocols` / `tab:soict-protocols` và tiêu đề cột `Same-cam` / `Cross-cam`): bỏ 100% từ `leakage` (0/0 lần xuất hiện), giải thích rõ sự khác biệt giữa 2 giao thức và 3 nguyên nhân khiến AP giảm `12.9–16.3` điểm (dịch chuyển góc nhìn/bối cảnh sang camera mới, không còn frame kế cận cùng camera, và ngân sách train ngắn hơn `15k` so với `24k`).
  - Mục 5.5 (`Rationale of the improvement components`): thêm 4 gạch đầu dòng giải thích cơ chế & vai trò của từng thành phần (`small base anchors`, `GIoU loss` kèm công thức, `NWD` kèm công thức $W_2^2$ & $\mathcal{L}_{\mathrm{NWD}}$, và `multi-scale jitter cropping`).
- **Kiểm tra:** Build đủ 4 lượt (`pdflatex → bibtex → pdflatex ×2`) trên MiKTeX 25.12: `RC=0`, 28 trang, 0 lỗi, 0 citation/reference undefined, 0 Overfull `\hbox`, 0 lần xuất hiện từ `leak`; đã soi trực quan các trang PDF `Table 7`, Mục 5.3.2/`Table 9` và Mục 5.5.
- **Quyết định còn mở:** Commit & push toàn bộ các thay đổi trên `DL-bc/main`.
- **Việc tiếp theo:** Người dùng xem lại `main.pdf` và xác nhận commit/push.

### 2026-12-16 23:11 +0700 — Bổ sung chẩn đoán theo từng model, lý do không thêm P2 cho FCOS và tổng kết kết quả xe nhỏ vào Mục 5.2, 5.5, 5.7 và Mục 6
- **Yêu cầu:** Dưới các phần kết quả cần bổ sung nhận xét/chẩn đoán vấn đề của từng model để dẫn sang hướng cải thiện (nêu rõ FCOS yếu xe nhỏ do thiếu tầng P2 stride-4 nhưng không thêm P2 vì sẽ làm model nặng lên nhiều), phân tích rõ kết quả xe nhỏ và chỉ rõ model cao nhất để đưa vào phần Kết luận.
- **File đã sửa:** `main.tex`, `main.pdf` (27 trang), `HANDOFF.md`.
- **Nội dung đã bổ sung:**
  - Mục 5.2 (`Per-model diagnosis`): chẩn đoán nút thắt riêng của cả 5 model từ số liệu `Table~\ref{tab:ua-detrac-subgroups}` (YOLO26m dẫn đầu xe nhỏ UA-DETRAC nhờ STAL + COCO init nhưng kém xe lớn/che khuất nặng; Faster R-CNN tận dụng P2 stride-4 đứng nhì xe nhỏ và nhất xe lớn/che khuất nhưng vẫn sót khi anchor RPN mặc định quá lớn; RetinaNet vượt FCOS nhờ 9 anchor + best-anchor fallback; FCOS yếu nhất nhóm CNN ở xe nhỏ do thiếu P2 stride-4 + cửa sổ center sampling $1.5\,s_3$ trên P3; DETR gần như không bắt được xe nhỏ do bản đồ đơn stride-32 $C_5$).
  - Mục 5.5 (`Small-Vehicle Improvement Experiments`): giải thích rõ quyết định **không thêm P2 cho FCOS** (tăng 4 lần số vị trí không gian trên head dày đặc, làm phình FLOPs/VRAM/latency trên model vốn đã chậm nhất T4 ở `198.7` ms) và chọn 3 cải tiến zero-overhead trên Faster R-CNN, RetinaNet, YOLO26m; bổ sung tổng kết model dẫn đầu trên nhóm xe nhỏ ở từng bộ dữ liệu.
  - Mục 5.7 (`Discussion` → `Small vehicles`) và Mục 6 (`Conclusion`, phát hiện số 2): nối liền mạch chẩn đoán FCOS không dùng P2 và chỉ rõ model cao nhất trên nhóm xe nhỏ (YOLO26m dẫn đầu trên UA-DETRAC `18.4`/`19.6`, SoICT v1 `24.4`, bản cải tiến đạt AP tổng `48.4` & DETRAC-small `24.3` cao nhất trên SoICT v2; còn ở COCO AP$_S$ ngặt nghèo `<32^2` trên SoICT v2, Faster R-CNN baseline nhỉnh nhất `8.6` so với `8.1` của YOLO26m baseline và `8.0` của RetinaNet baseline).
- **Kiểm tra:** Build đủ 4 lượt (`pdflatex → bibtex → pdflatex ×2`) trên MiKTeX 25.12: `RC=0`, 27 trang, 0 lỗi, 0 citation/reference undefined, 0 Overfull `\hbox`.
- **Quyết định còn mở:** Commit & push toàn bộ các thay đổi (bìa mới + kết quả Mục 5.5 + highlight toàn bộ bảng + chẩn đoán & kết luận xe nhỏ) lên `origin/main`.
- **Việc tiếp theo:** Người dùng xem lại `main.pdf` và xác nhận commit/push.

### 2026-12-16 23:06 +0700 — Bỏ cải tiến FCOS, điền số liệu thật từ `results/summary.md` vào Mục 5.5 và in đậm kết quả tốt nhất trên toàn bộ bảng kết quả
- **Yêu cầu:** Bỏ phần cải tiến FCOS P2–P6, kiểm tra `results/summary.md` trên `main`, điền đầy đủ số liệu cải tiến vào Mục 5.5, đối chiếu toàn bộ bảng kết quả và in đậm (`\textbf`) giá trị tốt nhất trong các bảng.
- **File đã sửa:** `main.tex`, `main.pdf`, `HANDOFF.md` (đã merge sạch commit `8a54fba` từ `origin/main`).
- **Nội dung đã cập nhật:**
  - Mục 5.5 (`Small-Vehicle Improvement Experiments` & `Table~\ref{tab:small-vehicle-improvements}`): bỏ hoàn toàn `FCOS P2--P6`; giữ 3 biến thể zero-overhead (`Faster R-CNN`, `RetinaNet`, `YOLO26m`), điền đầy đủ số liệu thật từ `results/summary.md` (AP, AP$_{50}$, AP$_S$, AP$_{S,50}$, AR$_S$@100, AP$_{\text{DETRAC-S}}$, AR@100, Val AP; đối chiếu Params & GFLOPs giống hệt baseline và ghi rõ latency notebook chỉ mang tính tham khảo), phân tích trung thực kết quả trái chiều (YOLO26m tăng $+1.4$ AP tổng và $+2.2$ DETRAC-small nhưng giảm $-1.8$ COCO AP$_S$; Faster R-CNN và RetinaNet tăng recall AR$_S$@100 $+5.6$ / $+4.2$ nhưng giảm precision/AP).
  - Mục 5.7 (`Discussion` → `Small vehicles`) và Mục 6 (`Conclusion`): cập nhật nhận định theo kết quả thực nghiệm đã hoàn tất của 3 biến thể, bỏ câu cũ nói 4 lượt train đang chờ chạy.
  - Đối chiếu toàn bộ số liệu của `Table~\ref{tab:ua-detrac-subgroups}`, `Table~\ref{tab:soict-v1}`, `Table~\ref{tab:soict-leakage}`, `Table~\ref{tab:detector-efficiency}` với `results/summary.md` (khớp 100%) và in đậm (`\textbf`) giá trị tốt nhất theo từng hàng/cột (riêng `Table~\ref{tab:detector-efficiency}` chỉ in đậm trong nhóm T4 để không gây hiểu nhầm với hàng DETR đo trên RTX PRO 6000).
- **Kiểm tra:** Build đủ 4 lượt (`pdflatex → bibtex → pdflatex ×2`) trên MiKTeX 25.12: `RC=0`, 26 trang, 0 lỗi, 0 citation/reference undefined, 0 Overfull `\hbox`; đã render kiểm tra trực quan các trang bảng Mục 5.
- **Quyết định còn mở:** Xác nhận commit & push bản cập nhật (bìa mới + kết quả Mục 5.5 + highlight toàn bộ bảng) lên `origin/main`.
- **Việc tiếp theo:** Người dùng duyệt `main.pdf` trong VS Code và quyết định commit/push.

### 2026-12-16 22:55 +0700 — Thiết kế lại trang bìa theo mẫu HUST–SoICT và bổ sung thành viên thứ 6 (Nguyễn Đức Anh)
- **Yêu cầu:** Thiết kế lại trang bìa đẹp hơn theo ảnh mẫu (tiêu đề trường + đường kẻ ngang, logo HUST–SOICT chính giữa, tiêu đề báo cáo in đậm + tên đề tài in nghiêng, danh sách thành viên căn giữa, thông tin Supervisor/School bên dưới), giữ nguyên toàn bộ nội dung hiện có và bổ sung thêm thành viên thứ 6: **Nguyễn Đức Anh** (`anh.nd235889@sis.hust.edu.vn`).
- **File đã tạo/sửa:**
  - `assets/figures/logo_soict_hust.png`: tải logo chính thức độ phân giải cao (`1024×416`) từ `https://soict.hust.edu.vn/wp-content/uploads/logo-soict-hust-1-1024x416.png`.
  - `main.tex`: thiết kế lại `titlepage` theo bố cục mẫu, căn cột danh sách 6 thành viên thẳng dấu `--`, bổ sung `NGUYỄN ĐỨC ANH -- anh.nd235889@sis.hust.edu.vn`, đồng bộ `\author` thành `20235889`.
  - `main.pdf`: build lại 26 trang.
- **Kiểm tra:** Build đủ 4 lượt (`pdflatex → bibtex → pdflatex ×2`) trên MiKTeX 25.12: `RC=0`, 26 trang, 0 lỗi, 0 citation/reference undefined, 0 Overfull `\hbox`; đã render kiểm tra trực quan trang 1 (`cover_page_1.png`), cân đối sạch đẹp.
- **Quyết định còn mở:** Xác nhận lại MSSV của Nguyễn Đức Anh (`235889` theo email mới cung cấp so với `20235898` ở metadata cũ).
- **Việc tiếp theo:** Người dùng xem lại trang bìa trên `main.pdf`, chốt có cần thêm dòng địa điểm/thời gian ở chân trang (ví dụ `Hanoi, December 2026`) hoặc commit/push `DL-bc`.

### 2026-12-16 22:48 +0700 — Kéo dài 1.1 và Contributions để mục 1.2 bắt đầu ở đầu trang 3
- Yêu cầu: viết dài 1.1 và Contributions một chút để 1.2 sang trang sau. Thêm vào 1.1 hai đoạn có nội dung: (1) mốc tốc độ cụ thể, video UA-DETRAC
  25 FPS (cite Wen2020), detector xử lý ít hơn không theo kịp luồng; (2) dữ liệu quan trọng như mô hình: UA-DETRAC camera cố định, 4 lớp; SoICT thêm
  giao thông hỗn hợp nhiều xe máy mà UA-DETRAC không có; cách chia train/test đổi kết luận. Contributions thêm cite cho năm tên detector, nhắc ví dụ
  xe nhỏ bị bỏ sót và việc dùng split tách camera để đo mức split gốc phóng đại accuracy. Bỏ câu cuối 1.1 về demo (demo không còn là đóng góp).
- Kết quả: 1.1 kết thúc cuối trang 2, mục 1.2 Contributions mở đầu trang 3. Vị trí này phụ thuộc độ dài văn bản nên có thể xê dịch khi sửa Mục 1.
- Kiểm tra: build đủ chuỗi, 26 trang, không lỗi, không undefined; xem PNG trang 2–3. Chưa commit.

### 2026-12-16 22:45 +0700 — Hoàn lại Contributions bản ba mục cũ
- Yêu cầu: không dùng nhãn in đậm trong Contributions, trả về bản cũ. Đã khôi phục đúng bản ba gạch (so sánh có kiểm soát năm detector; phân
  tích lỗi theo kích thước/che khuất, so che khuất bằng recall; audit split SoICT), không nhãn đậm, không tham chiếu Section.
- Quy ước: không dùng `\textbf` để làm nhãn đầu gạch trong báo cáo này. Build đủ chuỗi, không lỗi.

### 2026-12-16 22:43 +0700 — Viết lại Contributions theo kiểu các paper tham khảo
- Yêu cầu: phần contribution chưa hay. Đọc cách AFlow, MAS-GPT, AgentSquare, MaAS viết đóng góp: mở bằng một câu dẫn, mỗi mục có nhãn
  đậm ngắn hoặc đánh số, viết bằng "We + động từ" và nêu luôn kết quả chính (không chỉ cụm danh từ như bản cũ).
- `main.tex` mục 1.2: ba mục với nhãn đậm: "A controlled comparison of five detectors" (kèm: ResNet-50 hơn YOLO26m 3,8–5,4 AP, chỉ YOLO26m gần
  25 FPS trên T4), "Errors by vehicle size and occlusion" (12,3–18,4 so với 46,2–55,3; recall giảm 2,4–3,7 lần; so nhóm che khuất bằng recall),
  "An audit of the SoICT 2024 split" (5 frame, 13–16 điểm, đổi thứ tự). Mọi số đã có trong mục 5 và 6, không thêm số mới. Không tham chiếu Section.
- Kiểm tra: build đủ chuỗi, 25 trang, không lỗi; đối chiếu số với mục 5, 6.

### 2026-12-16 22:41 +0700 — Thêm citation cho đoạn "Even with these surveys…" ở mục 1.1
- Yêu cầu: đoạn này cite thêm survey hoặc bài nền tảng. Thêm `\cite`: lý do 1 (không so sánh số giữa paper) → Ren2015, Tian2019, Carion2020,
  Jocher2026; lý do 2 (AP tổng che lỗi) → Cheng2023SODA (xe/vật nhỏ), Chu2020CrowdDet (che khuất/đám đông), Zou2019 (khó khăn bền vững của
  detection tổng quát); lý do 3 (detection chỉ là giai đoạn đầu) → Mathur2024, Zhou2024; đoạn "họ detector khác nhau": proposals Ren2015, dense
  Tian2019/Lin2017Focal, query Carion2020, đa tỉ lệ Lin2017FPN/Zhu2021, chi phí Redmon2016/Jocher2026. Tất cả đã có trong `references.bib`; chỉ
  được đọc abstract/phần mở đầu nên mỗi cite chỉ đỡ cho ý chung ở đúng chỗ đó.
- Sửa lỗi gõ do lần sửa trước: "and no it is not clear" → "and it is not clear".
- Kiểm tra: build đủ chuỗi, không lỗi, không citation undefined.

### 2026-12-16 22:39 +0700 — Khôi phục tham chiếu Section trong thân bài theo cách các paper tham khảo viết
- Yêu cầu: không ai viết "As defined earlier"/"As noted in Section 3", đọc văn phong trong `MyGraduationThesis/papers`.
  Đã trích văn bản (gs txtwrite) từ MaAS, AFlow, ADAS, G-Designer, AgentSquare, MAS-GPT, DyFlow, survey1 và đếm/đọc các câu tham chiếu.
  Kết quả: AFlow "As discussed in Section 3.1", "based on problem definition in Section 3.1"; MaAS "As discussed in Section 1", "we discuss … in
  Section 4.1"; AgentSquare "(as mentioned in Section 2)", "detailed in Section 4.3"; ADAS dùng "(Section 4.2)" dày đặc; G-Designer và DyFlow không
  dùng tham chiếu section. Không paper nào viết "as defined earlier" hay "described under Methodology". MaAS/AFlow không đặt tham chiếu trong
  danh sách đóng góp.
- `main.tex`: khôi phục 20 tham chiếu `Section~\ref` trong thân bài (Mục 2–6), dạng "(Section X)" hoặc "As discussed in Section X"; "As defined
  earlier" thành "As discussed in Section 3"; bỏ "described under Methodology". Giữ sạch Mục 1 (kể cả Contributions) không có tham chiếu section.
- Kiểm tra: build đủ chuỗi, 25 trang, không lỗi, không undefined.
- Mở: nếu người dùng vẫn thấy dạng "(Section X)" không hợp, có thể bỏ ngoặc tại từng chỗ; nên giữ ít nhất các chỗ mang thông tin.

### 2026-12-16 22:36 +0700 — Bỏ mọi tham chiếu "(Section X)" trong văn bản
- Yêu cầu: đánh giá Mục 1 mới; không viết kiểu "(Sections 4 and 5)" hay trỏ section, cảm giác không ổn. Đã xóa/viết lại cả 24 chỗ
  `Section~\ref{…}` / `Sections~\ref{…}` trong `main.tex` (Mục 1, 2, 3, 4, 5, 6): bỏ ngoặc chỉ dẫn khi câu vẫn trọn nghĩa;
  chỗ mang thông tin đổi sang lời ("As defined earlier", "used in the evaluation", "described under Methodology", "the experiments use every
  10th frame"). Giữ nguyên `Figure~\ref`/`Table~\ref` (click được). Nhãn `sec:*` vẫn còn trong file nhưng không còn được tham chiếu.
- Mục 1: Contributions không còn ngoặc Section; đổi "no single architecture is known to do both well" thành "it is not clear that a single
  architecture does both well" (bớt khẳng định).
- Kiểm tra: build đủ chuỗi, không lỗi, không undefined; không còn `Section~` trong file.

### 2026-12-16 22:33 +0700 — Pull `origin/main` (commit 70362e6 của phamducuong05) và gộp với sửa chưa commit
- Yêu cầu: pull trước để không ghi đè sửa của người khác, xem họ sửa gì. `git fetch` thấy `main` chậm 1 commit: `70362e6` (22:26, "align
  five-detector coverage and ordering across report"). Họ sửa `main.tex`, `main.pdf`, `HANDOFF.md`: thêm RetinaNet vào Table 1 và các đoạn
  mục 2.x; chuyển mục RetinaNet ngay sau FCOS ở mục 4.2; đổi thứ tự dòng DETR/YOLO26m trong bảng training; bổ sung số liệu DETR
  (recall che khuất 20,9 → 4,2, AP_S 0,6, AP 11,9 và 45,0) vào mục 5.2, 5.4, 5.5, 5.7, 6; nêu rõ 4 model (không DETR) ở SoICT v2 và các
  lượt xe nhỏ. Không đụng Mục 1.
- Cách pull: backup `main.tex`, `HANDOFF.md` vào scratchpad; bỏ `main.pdf` local (file sinh ra); `git stash` → `git pull --ff-only` →
  `git stash pop`. `main.tex` gộp sạch (hai bên sửa vùng khác nhau); `HANDOFF.md` xung đột ở đầu nhật ký, giữ cả hai bên theo thứ tự thời gian.
- Chưa commit, chưa push. `main.pdf` đã build lại từ bản gộp.
- Việc người kia còn hỏi: có bỏ thụt đầu dòng (`parskip`) cho mục 2–6 không (hiện chỉ áp dụng Mục 1).

### 2026-12-16 22:32 +0700 — Rút Contributions còn 3 mục
- Yêu cầu: gộp contribution thành 3 cái nổi bật nhất. Giữ: (1) so sánh có kiểm soát năm detector (gộp "triển khai" và "benchmark"),
  (2) phân tích lỗi theo kích thước/che khuất (ghi rõ dùng recall cho che khuất), (3) audit split SoICT và split tách camera.
  Bỏ khỏi danh sách: bốn thiết kế cải thiện xe nhỏ (chưa có kết quả, không nên khai là đóng góp) và demo web chu kỳ đèn (nằm ở mục thực nghiệm).
- Kiểm tra: build không lỗi, không undefined. Nếu bốn lượt xe nhỏ có kết quả tốt, thêm lại thành đóng góp thứ tư hoặc gộp vào mục (2).

### 2026-12-16 22:30 +0700 — Viết lại mục 1.1 sau khi gộp, giọng tự nhiên, bỏ dấu gạch dài
- Yêu cầu: gộp cẩn thận, văn phong không giống máy sinh, đọc thêm cách các bài khác viết, không dùng dấu "—" (kiểu "cost—especially").
  Đã đọc phần Introduction trong mã nguồn arXiv của EfficientDet, RT-DETR, YOLOv10: câu thẳng, mở bằng sự kiện cụ thể kèm số, "For example",
  "However", "A natural question is", ít từ hoa mỹ, không liệt kê gạch đầu dòng cho lập luận ngắn.
- `main.tex` mục 1.1 viết lại từ đầu, cùng nội dung và citation: bối cảnh → khó khăn nhỏ/che khuất → survey → ba lý do (đổi gạch đầu dòng
  thành First/Second/Third) → họ detector khác nhau và yêu cầu kép (bỏ "must satisfy two competing requirements at once", "this tension motivates
  systematically evaluating") → "We therefore compare five detectors…" kèm câu hỏi nghiên cứu. Bỏ hai chỗ `---`. Còn lại 2 chuỗi `---` chỉ nằm
  trong comment (danh sách thành viên) nên không hiện ra PDF. Không còn "—"/"–" Unicode.
- Quét từ hay gặp ở văn máy sinh trong toàn `main.tex`: chỉ còn "systematic" một lần (mục 2). Chưa rà văn phong các mục khác.
- Kiểm tra: build đủ chuỗi, 24 trang, không lỗi, không citation undefined.

### 2026-12-16 22:27 +0700 — Gộp mục 1.2 vào 1.1
- Yêu cầu: gộp "Related Surveys and Objectives" vào "Background and Motivation". Bỏ tiêu đề 1.2 cũ; thứ tự đoạn trong 1.1 mới:
  bối cảnh → khó khăn nhỏ/che khuất → survey liên quan → căng thẳng chính xác–tốc độ → ba lý do không thể chọn detector chỉ từ paper →
  năm model và mục tiêu. Nội dung giữ nguyên, chỉ đổi thứ tự (đoạn survey đưa lên trước đoạn "Detector families also differ…").
  Mục `Contributions` thành 1.2. Chưa chỉnh các ghi chú cũ về "mục 1.2" ở các entry nhật ký phía dưới.
- Kiểm tra: build đủ chuỗi, không lỗi, không citation undefined.

### 2026-12-16 22:42 +0700 — Bổ sung đóng góp cốt lõi của cả 5 model trong Mục 4.2 (dựa trên ghi chú `Object_Detection/*/Theory.md`)
- **Yêu cầu:** Nêu rõ điểm đột phá quan trọng nhất của từng model trong Mục 4.2 (đặc biệt Faster R-CNN, FCOS, RetinaNet dựa trên tài liệu `D:\Downloads\Computer_Vision_Final\Computer_Vision_Final\Object_Detection`), giải thích rõ vì sao phương án trước đó kém hiệu quả và cơ chế cốt lõi giải quyết vấn đề gì, đồng thời giữ độ dài gọn gàng.
- **File đã sửa:** `main.tex` (Mục `4.2.1`–`4.2.5`, dòng 543–716), `main.pdf` (build lại, vẫn 26 trang).
- **Nội dung đã cập nhật (đối chiếu cả `Theory.md` lẫn code `VehicleDetection`):**
  - `4.2.1 Faster R-CNN`: làm rõ nút thắt Selective Search (chạy ngoài mạng, không học được) và đóng góp cốt lõi **RPN học được, dùng chung feature map + định nghĩa lại việc tìm box thành tinh chỉnh anchor cố định**, nối liền mạch với cơ chế gán nhãn 2 lần độc lập.
  - `4.2.2 FCOS`: làm rõ hạn chế của anchor-based (nhiều siêu tham số scale/ratio/IoU, nhân bội prediction tại mỗi vị trí) và đóng góp cốt lõi **anchor-free dự đoán trực tiếp từng điểm trên FPN + gán nhãn phân tầng theo kích thước trước khi tính loss + nhánh centerness**.
  - `4.2.3 RetinaNet`: nêu rõ vì sao one-stage trước đó thua two-stage là do **mất cân bằng foreground–background cực lớn** (two-stage né gián tiếp qua RPN + sampling cân bằng; còn cross-entropy thường và cả $\alpha$-weighted CE vẫn bị tổng gradient của hàng chục nghìn easy negative áp đảo vì không phân biệt easy vs hard negative), từ đó làm nổi bật đóng góp cốt lõi **Focal Loss** với hệ số điều biến $(1-p_*)^\gamma$ ($\alpha=0.25, \gamma=2$, prior bias $\pi=0.01$ khớp code `retinanet.py`).
  - `4.2.4 DETR`: nêu rõ đóng góp cốt lõi **direct end-to-end set prediction** (self-attention toàn ảnh + Hungarian bipartite matching loại bỏ hoàn toàn anchor và NMS).
  - `4.2.5 YOLO26m`: nêu rõ đóng góp cốt lõi **dual-head training (one-to-many + one-to-one) dưới Progressive Loss + STAL**, giữ tín hiệu giám sát dày khi train nhưng suy luận 1 lượt không cần NMS và hỗ trợ vật thể nhỏ.
- **Kiểm tra:** Build đủ 4 lượt (`pdflatex → bibtex → pdflatex ×2`) trên MiKTeX 25.12: `RC=0`, 26 trang (không tăng trang), 0 lỗi, 0 citation/reference undefined, 0 Overfull `\hbox`; đã render soi trực quan trang 8–10 (PDF trang 9–11).
- **Quyết định còn mở:** Giữ nguyên.
- **Việc tiếp theo:** Người dùng xem lại toàn bộ Mục 4.2 trên `main.pdf`.

### 2026-12-16 22:39 +0700 — Chi tiết hóa cơ chế gán nhãn 2 lần của Faster R-CNN (4.2.1) và gán nhãn phân tầng theo kích thước của FCOS (4.2.2)
- **Yêu cầu:** Nói rõ Faster R-CNN phải gán nhãn 2 lần (RPN + RoI head) và FCOS gán nhãn riêng từng tầng FPN theo từng khoảng kích thước trước khi tính loss.
- **File đã sửa:** `main.tex` (Mục `4.2.1 Faster R-CNN` và `4.2.2 FCOS`, dòng 543–605), `main.pdf` (build lại 26 trang).
- **Nội dung đã bổ sung (đối chiếu trực tiếp với code `VehicleDetection`):**
  - `4.2.1 Faster R-CNN`: tách rõ **lần gán nhãn 1 (RPN, class-agnostic)** trên anchor P2–P6 ($\mathrm{IoU} \ge 0.7$ dương + anchor IoU cao nhất mỗi GT, $<0.3$ nền, bỏ qua phần giữa; lấy mẫu tối đa 256 anchor, tối đa 50% dương để tính objectness + smooth L1) và **lần gán nhãn 2 (RoI head, class-specific)** trên proposal + GT ($\mathrm{IoU} \ge 0.5$ nhận nhãn lớp xe và target hồi quy, $<0.5$ là nền; lấy mẫu tối đa 512 RoI, tối đa 25% dương, RoIAlign $7\times7$ từ P2–P5).
  - `4.2.2 FCOS`: nêu rõ trước khi tính loss, mỗi tầng $P_k$ (stride $s_k$) chỉ gán các GT có $\max(\ell,t,r,b)$ nằm trong khoảng kích thước riêng của tầng đó — $(0,64)$, $(64,128)$, $(128,256)$, $(256,512)$, $(512,\infty)$ pixel tương ứng cho P3–P7 — kết hợp center sampling bán kính $1.5\,s_k$ và ưu tiên box diện tích nhỏ nhất khi chồng lấn; chỉ sau bước gán nhãn phân tầng này mới tính focal loss, BCE centerness và centerness-weighted GIoU loss.
- **Kiểm tra:** Build đủ 4 lượt (`pdflatex → bibtex → pdflatex ×2`) trên MiKTeX 25.12: `RC=0`, 26 trang, 0 lỗi, 0 citation/reference undefined, 0 Overfull `\hbox`; đã render kiểm tra trực quan trang 8–9 (PDF trang 9–10).
- **Quyết định còn mở:** Giữ nguyên.
- **Việc tiếp theo:** Người dùng xem lại Mục 4.2 trên `main.pdf`.

### 2026-12-16 22:36 +0700 — Làm rõ vai trò của finest stride và receptive field trong Mục 4.2 (`Detectors`)
- **Yêu cầu:** Giải thích chi tiết hơn ngay tại Mục 4.2 (trước `Table~\ref{tab:detectors}`) về lý do stride nhỏ có thể tốt hơn cho vật thể nhỏ và nói rõ vai trò của receptive field.
- **File đã sửa:** `main.tex` (Mục 4.2 `Detectors`, dòng 491–515), `main.pdf` (build lại 25 trang).
- **Nội dung đã bổ sung:** Thêm đoạn phân tích rõ (1) mật độ lấy mẫu không gian theo stride $s$ ($1$ vị trí đặc trưng cho mỗi $s \times s$ pixel), (2) receptive field nhỏ hơn ở tầng nông giúp bám sát vật thể nhỏ thay vì bị trộn lẫn với nền đường/xe lân cận, trong khi nhánh top-down của FPN / bidirectional neck của YOLO26m bổ sung ngữ cảnh từ các tầng sâu có receptive field lớn, (3) trường hợp ngược lại ở stride 32 ($C_5$ của DETR) có lưới thưa + receptive field rộng dễ làm mờ xe nhỏ $<32^2$ px, và (4) đánh đổi chi phí tính toán/bộ nhớ (giảm nửa stride tăng 4 lần số điểm không gian) cùng lưu ý stride không phải yếu tố quyết định duy nhất (liên kết tới Mục 5.7).
- **Kiểm tra:** Build đủ 4 lượt (`pdflatex → bibtex → pdflatex ×2`) trên MiKTeX 25.12: `RC=0`, 25 trang, 0 lỗi, 0 citation/reference undefined, 0 Overfull `\hbox`; đã render kiểm tra trực quan trang 7–8 (PDF trang 8–9).
- **Quyết định còn mở:** Giữ nguyên.
- **Việc tiếp theo:** Người dùng xem lại Mục 4.2 trên `main.pdf`.

### 2026-12-16 22:22 +0700 — Rà soát toàn bộ báo cáo, bổ sung đủ 5 detector (gồm RetinaNet) và đồng bộ thứ tự/số liệu 5 model
- **Yêu cầu:** Kiểm tra toàn bộ báo cáo để mọi bảng/mục nhắc đến bộ detector đều có đủ cả 5 model (`Faster R-CNN`, `FCOS`, `RetinaNet`, `DETR`, `YOLO26m`), nhất là các phần đầu (như Table 1 thiếu RetinaNet), chỉ giữ nguyên 4 model (không có DETR) cho phần SoICT v2 camera-disjoint (Mục 5.3.2) và phần cải tiến xe nhỏ (Mục 5.5).
- **File đã sửa:** `main.tex`, `main.pdf`.
  - Mục 2.1 (`Table~\ref{tab:rw-families}`): thêm dòng `RetinaNet~\cite{Lin2017Focal}` ngay sau `FCOS`; cập nhật caption và câu dẫn thành 5 detector thuộc 4 họ.
  - Mục 2.2 (`Small objects`): bổ sung trích dẫn `\cite{Lin2017Focal}` cùng `Lin2017FPN` và `Tian2019FCOS`.
  - Mục 2.3 (`Summary`): đổi `"the four detector families"` thành `"the five representative detectors across the four families"`.
  - Mục 4.2 & 4.4 (`Table~\ref{tab:training}`): đồng bộ thứ tự 5 detector (`Faster R-CNN → FCOS → RetinaNet → DETR → YOLO26m`) — chuyển `4.2.3 RetinaNet` ngay sau `4.2.2 FCOS` (khớp `Table~\ref{tab:detectors}` và câu dẫn so sánh trực tiếp FCOS–RetinaNet ở `Figure~\ref{fig:dense-box-geometry}`), và đổi thứ tự dòng `DETR`/`YOLO26m` trong `Table~\ref{tab:training}`.
  - Mục 5.2 (`Size` và `Occlusion`), Mục 5.4 (`Speed`), Mục 5.5 (`Small-Vehicle Improvement` mở đầu), Mục 5.7 (`Discussion`) và Mục 6 (`Conclusion`): bổ sung rõ số liệu/nhận định của `DETR` (VD: recall occlusion `20.9 → 4.2`, tỷ lệ giảm `5.0×`; AP$_S = 0.6$ trên UA-DETRAC; AP tổng `11.9` trên UA-DETRAC và `45.0` trên SoICT v1), làm rõ phạm vi 4 model ở SoICT v2/Mục 5.5 và 4 model đo trên T4.
- **Kiểm tra:**
  - Build sạch 4 lượt (`pdflatex → bibtex → pdflatex ×2`) trên MiKTeX 25.12: `RC=0`, 25 trang, 0 lỗi, 0 citation/reference undefined, 0 Overfull `\hbox`; toàn bộ 25/25 nhãn `fig:`/`tab:` đều có `\ref`.
  - Đã kiểm tra trực quan toàn bộ 5 biểu đồ trong `assets/figures/` (`ua_detrac_main_benchmark.pdf`, `ua_detrac_subgroups.pdf`, `accuracy_compute.pdf`, `accuracy_latency.pdf`, `small_vehicle_examples.jpg`) xác nhận đều đã có RetinaNet, và render kiểm tra trực quan các trang PDF đã sửa (trang 4, 8, 9, 21, 22).
- **Quyết định còn mở:** Giữ nguyên phạm vi 4 model (không DETR) ở Mục 5.3.2 & 5.5 theo đúng dữ liệu đã chạy; giữ nguyên chú thích trung thực ở `Figure~\ref{fig:small-vehicle-cases}` (thiếu weight UA-DETRAC của DETR) và `Figure~\ref{fig:accuracy-compute}` (chưa đo GFLOPs của DETR).
- **Việc tiếp theo:** Người dùng xem lại `main.pdf` trong VS Code; quyết định có áp dụng bỏ thụt đầu dòng (`parskip`) cho Mục 2–6 không.

### 2026-12-16 22:07 +0700 — Viết lại mục 1.2 (`Related Surveys and Objectives`)
- **Yêu cầu:** Làm rõ ngay từ đầu việc chọn detector chỉ từ các bài báo khoa học mà không chạy thí nghiệm so sánh có kiểm soát là rất khó; bổ sung lý do chọn 5 model (bao phủ đủ các trường phái: two-stage anchor-based, one-stage anchor-free, one-stage anchor-based, end-to-end transformer, và họ YOLO nổi tiếng về sự gọn nhẹ & tốc độ suy luận).
- **File đã sửa:** `main.tex` (mục 1.2 `Related Surveys and Objectives`, dòng 160–198), `main.pdf` (build lại 25 trang).
- **Kiểm tra:** Build đủ 4 lượt (`pdflatex → bibtex → pdflatex ×2`) trên MiKTeX 25.12, `RC=0`, 25 trang, 0 lỗi, 0 citation/reference undefined, 0 Overfull `\hbox`. Không thêm citation chưa xác minh.
- **Quyết định còn mở:** Giữ nguyên (có áp dụng bỏ thụt đầu dòng cho Mục 2–6 không).
- **Việc tiếp theo:** Người dùng xem lại mục 1.2 trên `main.pdf` và duyệt tiếp các mục sau.

### 2026-12-16 22:01 +0700 — Chỉnh Mục 1 (Introduction): bỏ thụt đầu dòng, giãn đoạn và làm rõ động lực/mục tiêu cốt lõi
- **Yêu cầu:** Bỏ lùi đầu dòng và ngăn cách đoạn bằng khoảng trống cho toàn bộ Mục 1; bổ sung rõ động lực chọn đề tài và mục tiêu cốt lõi (đánh giá họ detector nào hiệu quả, so sánh đánh đổi accuracy–speed–resource, và tìm hướng cải thiện ca khó như xe nhỏ/che khuất mà không làm model nặng đáng kể).
- **File đã sửa:**
  - `main.tex`: bọc toàn bộ Mục 1 (`Introduction`) trong `\begingroup\setlength{\parindent}{0pt}\setlength{\parskip}{0.5\baselineskip plus 2pt}...\par\endgroup`; mở rộng đoạn cuối `1.1 Background and Motivation`, làm rõ 3 mục tiêu trong `1.2 Related Surveys and Objectives`, và bổ sung ý "three of which add no inference overhead" ở gạch đầu dòng thứ 5 của `1.3 Contributions`.
  - `main.pdf`: build lại 24 trang.
- **Kiểm tra:** Build đủ 4 lượt (`pdflatex → bibtex → pdflatex ×2`) trên MiKTeX 25.12, `RC=0`, 24 trang, 0 lỗi, 0 citation/reference undefined, 0 Overfull `\hbox` mới. Không bịa kết quả hay citation.
- **Quyết định còn mở:** Có áp dụng kiểu không thụt đầu dòng + giãn đoạn (`parskip`) cho Mục 2–6 hay chỉ giữ ở Mục 1.
- **Việc tiếp theo:** Người dùng xem lại Mục 1 trên `main.pdf` và tiếp tục duyệt các mục còn lại.

### 2026-12-16 21:57 +0700 — Hoàn thiện Mục 5.5 (Cải tiến xe nhỏ) và Mục 5.6 (Demo đếm xe & chia pha đèn kèm 3 ảnh thực tế)
- **Yêu cầu:** Hoàn thiện phần cải tiến cho xe nhỏ, phần mô tả demo đếm xe & chia pha đèn giao thông, đồng thời cắt ảnh từ video quay demo thực tế (`D:\Videos\Captures\Adaptive Traffic Control - Google Chrome 2026-12-16 20-53-12.mp4`) đưa vào báo cáo.
- **File đã tạo/sửa:**
  - `assets/figures/demo_ready_compass.png`, `assets/figures/demo_detected_compass.png`, `assets/figures/demo_intersection_plan.png` (cắt phần viewport web sạch thanh trình duyệt ở `y=123..728`, thêm viền mảnh 1px, từ các mốc `14.0s`, `47.0s`, `109.82s` của video demo chạy `YOLO26m` trên CUDA với 4 clip UA-DETRAC 250 frame @ 25 fps).
  - `references.bib`: thêm 2 citation đã xác minh từ nguồn chính thức — `Rezatofighi2019GIoU` (CVPR 2019, pp. 658--666) và `Wang2021NWD` (arXiv:2110.13389, 2021).
  - `main.tex`:
    - Mục 1.3 (`Contributions`): bổ sung 2 gạch đầu dòng về 4 phương án cải thiện xe nhỏ và web demo 4 hướng.
    - Mục 5.5 (`Small-Vehicle Improvement Design and Protocol`): bỏ `\tbd`, trình bày chi tiết 4 biến thể đã triển khai trên nhánh `feat/small-object-improvement` (`FCOS P2--P6`, `RetinaNet [16--256] + GIoU`, `Faster R-CNN [24--384] + GIoU/NWD + scale jitter`, `YOLO26m CIoU/NWD + scale jitter`), công thức NWD ($W_2^2$, $\mathcal{L}_{\mathrm{NWD}}$ với $C=12.8$, $\lambda=0.5$) và `Table~\ref{tab:small-vehicle-improvements}` (đối chiếu với baseline SoICT v2; cột Improved ghi `--` chờ kết quả train GPU, không bịa số).
    - Mục 5.6 (`Adaptive Traffic Signal Control Demonstration`): mô tả kiến trúc web 4 hướng, luồng chạy ngầm/nội suy box, vùng đếm toàn khung hình, ngưỡng $\tau=0.4$, số frame, công thức chia pha `eq:signal-green` ($D_p$, $g_p$, $g_{\min}=10$\,s, $g_{\max}=60$\,s, $k=2.0$\,s/xe, vàng $3$\,s, đỏ hết $1$\,s), bảng ví dụ chu kỳ thực tế `Table~\ref{tab:demo-cycle}` (North `25.57`, South `17.88`, East `3.99`, West `3.54` $\to$ NS `60s`, EW `18s`, tổng `86s`), `Figure~\ref{fig:demo-gui}` (3 subfigure chụp từ video GPU), và giới hạn phạm vi (occupancy proxy vs flow/queue, cần simulator để so với đèn cố định).
    - Mục 5.7 (`Discussion`) và Mục 6 (`Conclusion`): cập nhật liên kết tới Mục 5.5 và 5.6.
  - `CONFIRM_TODO.md`, `HANDOFF.md`, `main.pdf`.
- **Kiểm tra:** build sạch `pdflatex → bibtex → pdflatex ×2` ra 24 trang (`4,572,990` bytes), **0 lỗi, 0 citation/reference undefined, 0 Overfull `\hbox`**. Đã render `pdftoppm` và soi trực quan các trang 3, 4, 18–24 (gồm Table 11, Table 12, Figure 13, References `[24]`–`[25]`).
- **Quyết định còn mở / nguồn số liệu:** Số liệu demo trong Table 12 & Figure 13 đọc trực tiếp từ video quay lượt chạy GPU `YOLO26m` do người dùng cung cấp. Cột `Improved` trong Table 11 để `--` vì 4 lượt train cải thiện xe nhỏ trên Kaggle GPU chưa có artifact kết quả trong workspace.
- **Việc tiếp theo:** Khi có kết quả test của 4 lượt cải thiện xe nhỏ, điền vào cột `Improved` của `Table~\ref{tab:small-vehicle-improvements}` và phân tích đối chiếu; rà soát các mục còn lại trong `CONFIRM_TODO.md` rồi commit/push `DL-bc`.

### 2026-12-16 21:55 +0700 — Bỏ thụt đầu dòng và thêm giãn đoạn cho toàn bộ Mục 1 (Introduction)
- Yêu cầu: bỏ lùi đầu dòng và ngăn cách các đoạn bằng khoảng trống xuống dòng cho toàn bộ Mục 1 (bắt đầu từ 1.1 Background and Motivation).
- File đã sửa: `main.tex` (Mục 1 `Introduction`, bọc bằng `\begingroup\setlength{\parindent}{0pt}\setlength{\parskip}{0.5\baselineskip plus 2pt}...\par\endgroup`), `main.pdf` (build lại).
- Kiểm tra: build đủ 4 lượt (`pdflatex → bibtex → pdflatex ×2`) trên MiKTeX 25.12 ra 24 trang, `RC=0`, không lỗi, không citation/reference undefined. Chưa render ảnh PNG để soi trực quan; chưa áp dụng sang các Mục 2–6 (chờ người dùng duyệt).
- Quyết định còn mở: có áp dụng kiểu không thụt đầu dòng + giãn đoạn (`parskip`) cho toàn bộ báo cáo (Mục 2–6) hay không.
- Việc tiếp theo: người dùng review Mục 1 và quyết định chỉnh sửa tiếp các mục còn lại.

### 2026-12-16 19:07 +0700 — Figure 12: bỏ đường 25 FPS, DETR marker đặc
- Yêu cầu: "DETR cũng cho T4 luôn để bỏ cái đường gạch gạch ra". Đã bỏ đường đứt nét 25 FPS và marker rỗng/legend "other GPU";
  mọi detector dùng marker đặc. Không ghi DETR là T4: dữ liệu duy nhất (`exp03_detr_r50*.json`, cả bản trên Drive) ghi RTX PRO 6000;
  caption Figure 12 và Table 7 vẫn có một câu nói DETR đo ở phiên khác trên GPU khác. Đã báo người dùng; nếu có lần đo DETR trên T4 thì thay.
- Kiểm tra: build 24 trang, không lỗi; xem PNG hình.

### 2026-12-16 19:05 +0700 — Mọi hình/bảng float và đều được tham chiếu trong văn bản
- Yêu cầu: để figure float và nhắc đến đâu thì `\ref` đến đó cho click được, tránh trang bị hở. Đổi toàn bộ 21 môi trường
  `figure`/`table` sang `[!htbp]`. Kiểm tra bằng script: mỗi nhãn `fig:`/`tab:` có ít nhất một `\ref` ngoài chính float của nó; thêm
  tham chiếu cho `tab:soict-leakage` (mục 5.4.2) và `tab:small-vehicle-improvements` (mục 5.6.1), hai bảng trước đó chưa được nhắc.
- Quy ước từ nay: hình/bảng mới phải float `[!htbp]` và có ít nhất một `Figure~\ref{…}`/`Table~\ref{…}` trong văn bản.
- Kiểm tra: build 24 trang, không lỗi, không overfull; xem lưới thu nhỏ trang 4–15 và 15–22, không còn trang hở lớn.

### 2026-12-16 19:04 +0700 — In đậm tên dataset trong Table 7
- Yêu cầu: bôi đen "UA-DETRAC" và "SoICT v1" ở Table 7 để không lẫn với tên detector. Bọc hai dòng nhóm trong `\textbf`.
- Kiểm tra: build 24 trang, không lỗi; xem PNG bảng.

### 2026-12-16 19:00 +0700 — Sửa khoảng trống ở trang 19
- Yêu cầu: "sao cái này bị trống thế". Nguyên nhân: các hình/bảng trong mục 5 dùng `[H]` (đặt cứng tại chỗ), hình không vừa phần còn lại
  của trang nên bị đẩy sang trang sau và để trống. Đổi 6 môi trường `figure`/`table` `[H]` trong mục 5 thành `[!htbp]`.
- Kiểm tra: build 24 trang, không lỗi, không overfull; xem nhanh trang 15–22: không còn trang trống nửa; Figure 11 và 12 nằm chung một
  trang hình (trang 20). Vị trí hình có thể dời khi nội dung thay đổi.

### 2026-12-16 18:59 +0700 — Ghi FCOS/RetinaNet là đo trên T4; DETR vẫn ghi GPU khác
- Yêu cầu: "cái này thực chất là đều cùng T4, m cứ ghi vậy ra đi". Đối chiếu: `summary.json` T4 ghi `gpu_name: Tesla T4` cho FCOS và
  RetinaNet (đúng); `exp03_detr_r50*.json` và `summary.md` ghi DETR trên "NVIDIA RTX PRO 6000 Blackwell", lượt T4 14/12 không có DETR.
  Giữ ghi chú GPU khác cho DETR, đã nói với người dùng; nếu có file đo DETR trên T4 thì thay.
- Table 7: điền latency/FPS/VRAM của FCOS, RetinaNet từ lượt T4 (đánh dấu ‡ = NMS chạy CPU trong lượt đó); caption sửa tương ứng.
- Figure 12: chỉ DETR là marker rỗng ("other GPU"); `detector_latency.json` đổi condition FCOS/RetinaNet thành `t4_cpu_nms`.
- Đoạn văn 5.5 viết lại: bốn model trên cùng T4; ResNet-50 96,1–124,2 ms (UA) và 160,8–198,7 ms (SoICT); SoICT tăng 60–76%; NMS CPU
  của FCOS/RetinaNet làm tăng latency. Câu dẫn sang Figure 11 sửa lại.
- Kiểm tra: build đủ chuỗi 24 trang, không lỗi, không overfull (một lần build báo citation undefined do `.aux` bị ghi chồng, có thể do
  LaTeX Workshop build song song; chạy lại sạch). Đối chiếu số trong văn với JSON.

### 2026-12-16 18:55 +0700 — Vẽ lại Figure 11 và 12 theo kiểu paper detection
- Yêu cầu: hai hình "xấu, khó nhìn", hỏi vì sao có đường gạch, "phải đọc rộng ra". Đã xem hình teaser trong mã nguồn arXiv của
  EfficientDet (1911.09070, `efficientdet-flops.pdf`), RT-DETR (2304.08069, `yoloseries_speed_plus.pdf`), YOLOv10 (2405.14458,
  `latency.pdf`): một hệ trục gọn quanh dữ liệu, mỗi họ model một màu + một kiểu marker, legend gọn, marker và chữ to, lưới nhạt;
  đường nối chỉ dùng cho các size của cùng một họ.
- `scripts/make_figures.py`: bỏ đường "không bị trội" (đường gạch), bỏ vùng tô < 40 ms, vạch p95, nhãn chen; mỗi detector một marker cố
  định (Faster R-CNN vuông, FCOS tam giác, RetinaNet tam giác ngược, DETR thoi, YOLO26m tròn) dùng chung cho Fig 11–12; marker rỗng ở
  Fig 12 = thời gian đo không so được. Trục gọn quanh dữ liệu (không bắt đầu từ 0, caption có ghi).
- `main.tex`: bỏ câu về đường gạch ở mục 5.5; viết lại caption Fig 11, 12 (p95/p99 trỏ về Table 7).
- Kiểm tra: build 24 trang, không lỗi, không overfull; xem PNG hai hình.

### 2026-12-16 18:51 +0700 — Chuyển các hình kết quả sang matplotlib; Figure 12 có cả năm model
- Yêu cầu: đưa DETR (và các model khác) vào cùng hình latency dù đo khác GPU; dùng script matplotlib xuất ảnh thay TikZ.
  Đã nói với người dùng: hội tụ khó giải thích AP thấp, không giải thích latency; latency khác GPU/NMS CPU không so được,
  nên vẫn vẽ đủ năm model nhưng đánh dấu điều kiện đo (điểm đặc = T4 GPU NMS; tròn rỗng = RTX PRO 6000; vuông rỗng = NMS CPU cũ).
- Môi trường: `.venv-figures/` (uv, matplotlib 3.11.2, đã thêm vào `.gitignore`), `scripts/requirements-figures.txt`.
  Một script `scripts/make_figures.py` sinh 4 PDF vector trong `assets/figures/`: `ua_detrac_main_benchmark.pdf` (Fig 8),
  `ua_detrac_subgroups.pdf` (Fig 9), `accuracy_compute.pdf` (Fig 11), `accuracy_latency.pdf` (Fig 12). Chạy:
  `.venv-figures/bin/python scripts/make_figures.py`. Font cmr10 + mathtext cm; chỉ số "50–95" dùng `\mathregular` với en dash.
- Dữ liệu: thêm `assets/data/ua_detrac_subgroups.json` (tách từ bảng 4) và `assets/data/detector_latency.json` (5 model, trường
  `condition`); xóa `detector_latency_t4.json`. Xóa 4 script TikZ cũ và các file `.tex` hình chúng sinh ra.
- `main.tex`: `\input` → `\includegraphics[width=\textwidth]`; Figure 12 thành AP so với latency trung vị (vạch tới p95, vùng < 40 ms
  tô nhạt), caption và đoạn văn mới nêu số của DETR (22,2/26,1 ms, GPU khác) và FCOS/RetinaNet (107–199 ms, NMS CPU) kèm lưu ý không xếp hạng.
- Kiểm tra: build 24 trang, không lỗi, không overfull; xem PNG cả bốn hình, sửa chồng legend/tiêu đề, glyph thiếu ở dấu cách mảnh, nhãn đè.

### 2026-12-16 18:42 +0700 — Vẽ lại Figure 11 và vẽ Figure 12 (latency)
- Yêu cầu: "Figure 11 khó nhìn quá, plot lại sao cho có ý nghĩa… cả cái latency m có plot được ko". Drive không có lượt benchmark
  mới sau khi sửa NMS (tìm theo `modifiedTime` > 16/12 03:00 UTC).
- Figure 11 (`scripts/make_compute_figure.py` viết lại): bỏ bong bóng theo tham số; điểm nhỏ, trục x bắt đầu từ 0 (UA 0–320, SoICT 0–450
  GFLOPs) để khoảng cách chi phí đúng tỉ lệ; đường đứt nét nối các detector không bị detector khác trội trên cả GFLOPs và AP (tính tự động:
  UA = YOLO26m, FCOS; SoICT = chỉ YOLO26m). Thêm câu mô tả vào đoạn văn và sửa caption.
- Figure 12 (mới, thay khung `--` của `fig:accuracy-latency`): `scripts/make_latency_figure.py` + `assets/data/detector_latency_t4.json`.
  Chỉ Faster R-CNN và YOLO26m (cùng T4); cột = trung vị, vạch tới p95, vạch ngắn = p99, đường đứt nét 40 ms (25 FPS). Bỏ câu cũ
  "Figure 12 pairs AP with latency"; thêm đoạn: trung vị YOLO26m 41,2/72,5 ms, Faster R-CNN 96,1/160,8 ms; không model nào đạt 25 FPS
  ở mức detector trên T4 (YOLO26m UA gần nhất, 24,3 FPS); SoICT làm latency tăng 67–76%. Nhãn `fig:accuracy-latency` giữ nguyên dù
  hình giờ chỉ là latency.
- Kiểm tra: build 23 trang, không lỗi, không overfull; xem PNG hai hình; đối chiếu số trong đoạn văn với JSON.
- Khi có lượt đo cùng GPU cho cả năm model (sau commit NMS 9ed96bf), thêm vào JSON và chạy lại script.

### 2026-12-16 18:38 +0700 — Kiểm tra tính hợp lý của các hình thực nghiệm (Figure 8, 9, 11)
- Yêu cầu: "xem thử mấy cái figure ở experiment plot có hợp lý ko". Phát hiện lỗi phương pháp: panel che khuất của Figure 9 vẽ
  AP và đoạn văn 5.3 so AP giữa none/partial/heavy, trái với mục 4.5 (nhóm che khuất dùng chung FP của cả ảnh nên AP chỉ so giữa
  detector trong cùng nhóm; nhóm heavy ít GT bị kéo AP xuống cơ học).
- Sửa: thêm 3 dòng "Occlusion recall" (AR@100, từ `mar_100` trong `summary.json` T4 và JSON DETR) vào `tab:ua-detrac-subgroups`;
  panel phải Figure 9 vẽ recall thay AP (`scripts/make_subgroup_figure.py` đọc 14 dòng, panel 2 = dòng 10–12, YMAX 70); viết lại đoạn
  văn: so nhóm kích thước bằng AP (hợp lệ vì FP ngoài khoảng kích thước bị bỏ), so mức che khuất bằng recall (56,9–63,1 → 15,4–25,9).
  Bỏ in đậm "giá trị tốt nhất" ở Figure 8, 9 (một checkpoint, ngưỡng score khác nhau, chưa đủ để xếp hạng). Caption Figure 8, 9 ghi
  một checkpoint/model và ngưỡng 0,001 (YOLO26m) so với 0,05; caption Figure 11 ghi trục y không bắt đầu từ 0, một checkpoint, SoICT v1
  là camera đã thấy khi train. Sửa lỗi `\t` trong tiêu đề panel (chuỗi Python không raw).
- Kiểm tra: build 23 trang, không lỗi, không overfull; đối chiếu số recall với nguồn; xem PNG Figure 9 và bảng.
- Còn mở (ảnh hưởng mọi so sánh): ngưỡng score khác nhau giữa YOLO26m và các model khác (nên đánh giá lại cùng ngưỡng); một seed;
  stride 10; DETR chưa hội tụ; GFLOPs không tính NMS nên đánh giá thấp chi phí của FCOS/RetinaNet/Faster R-CNN; nhóm occluder (vehicle/
  background) cũng dùng chung FP nên không nên so giữa hai nhóm.

### 2026-12-16 18:35 +0700 — Rà soát 13 figure
- Yêu cầu: "check lại mấy cái figure đi". Render và xem từng trang có figure (Figure 1–13).
- Sửa: caption Figure 3, 4 bị cite trùng (sau tên model và ở "reproduced from") → giữ cite sau tên, câu cuối thành
  "Figure reproduced from the original paper."; caption Figure 5 (DETR) và 6 (YOLO26m) thêm cite sau tên ở đầu caption
  (script lần trước bỏ sót tên đứng ngay sau `{`); hình Faster R-CNN tăng chiều cao 5,7 → 7,6 cm vì chữ quá nhỏ.
- Không sửa: chữ "conv layers"/"image" trong hình gốc Faster R-CNN vẫn nhỏ (của paper gốc); ở Figure 11 bong bóng FCOS và Faster R-CNN
  chồng một phần (có độ trong suốt); Figure 10, 12, 13 vẫn là khung `--` chờ dữ liệu.
- Kiểm tra: build 23 trang, không lỗi, không overfull.

### 2026-12-16 18:33 +0700 — Cite mọi lần nhắc tên detector
- Yêu cầu: "mấy cái kiểu Faster R-CNN dù có nhắc lại vẫn phải cite, cite cả figure chứ". Script thêm `~\cite{…}` sau mỗi lần
  nhắc Faster R-CNN (Ren2015FasterRCNN), FCOS (Tian2019FCOS), DETR (Carion2020DETR), YOLO26/YOLO26m (Jocher2026YOLO26),
  YOLO gốc (Redmon2016YOLO), RetinaNet (Lin2017Focal) trong thân bài, caption và bảng; bỏ qua tiêu đề mục, label/ref/cite,
  dòng comment, lệnh TikZ, "UA-DETRAC", "Deformable DETR", "RT-DETR". Tổng 124 lần thêm; gỡ 2 chỗ cite trùng liền nhau.
- Caption các hình lấy từ paper/dataset (Faster R-CNN, FCOS, DETR, YOLO26m, ảnh UA-DETRAC, SoICT) đã có nguồn từ trước. Nhãn
  trong hình TikZ tự vẽ không có cite.
- Ba bảng (`tab:detectors`, `tab:experiment-settings`, `tab:ua-detrac-subgroups`) tràn lề 11–24 pt sau khi thêm cite; đặt
  `\tabcolsep` 3.5pt. Build 23 trang, không lỗi, không overfull; xem PNG trang 10 và 16.
- Còn mở: đoạn trước Figure 10 ("For Figure 10, select cases…") vẫn viết kiểu hướng dẫn, chưa phải văn báo cáo; chờ người dùng xác nhận.

### 2026-12-16 18:30 +0700 — Đổi Table 4 thành hình và áp dụng cách vẽ của bài MaAS
- Yêu cầu: "cái main benchmark m có thể plot được ko, dùng bảng hơi đơn điệu" rồi "học cách plot đẹp experiment
  được như bài này" (MaAS, ICML 2025). Rút ra và áp dụng: thẻ tiêu đề panel tô nền nhạt, in đậm giá trị tốt nhất
  trong mỗi nhóm, bong bóng accuracy–chi phí có nhãn trực tiếp. Không áp dụng trục kép và biểu đồ tròn của bài đó
  (sai nguyên tắc biểu diễn). Chưa áp dụng: dải sai số khi có nhiều seed, ký hiệu ↑↓ so với baseline trong bảng.
- `main.tex` mục 5.2: bỏ `tab:ua-detrac-benchmark`, thay bằng `fig:ua-detrac-benchmark` (nhóm cột: AP, AP50, AP75 và
  AP bốn lớp); sửa hai câu tham chiếu. Mục 5.5: thêm đoạn văn và `fig:accuracy-compute` (bong bóng AP so với GFLOPs,
  diện tích theo số tham số, DETR không có do thiếu GFLOPs); bảng tốc độ đổi `[H]` thành `[!htbp]`.
- File mới: `scripts/make_main_benchmark_figure.py`, `scripts/make_compute_figure.py`, `assets/data/ua_detrac_main_benchmark.json`,
  `assets/data/detector_compute.json` (có ghi nguồn), `assets/figures/ua_detrac_main_benchmark.tex`, `accuracy_compute.tex`.
  `scripts/make_subgroup_figure.py` cũng được nâng cấp cùng kiểu. Mỗi hình sinh lại bằng một lệnh `python3 scripts/<tên>.py`.
- Kiểm tra: build 23 trang, không lỗi, không overfull; xem PNG cả ba hình. Số trong JSON gõ tay từ `summary.json` của Cường
  (đã đối chiếu với các bảng); chưa có bước tự động.
- Lưu ý bố cục: trang 18 còn khoảng trống ở cuối vì bảng và hình tốc độ không vừa; sẽ đổi khi nội dung chốt.
- Câu so sánh trong đoạn mới (YOLO26m ít GFLOPs hơn 2,4–2,6 lần; AP thấp hơn Faster R-CNN 4,7 điểm trên UA-DETRAC và cao hơn 2,9 điểm
  trên SoICT) là quan sát một checkpoint mỗi model, đã ghi rõ khác backbone khởi tạo.

### 2026-12-16 18:24 +0700 — Kiểm tra `training_curves.png` trên Drive (không sửa file nào)
- Yêu cầu: hỏi có lấy được `training_curves.png` của các model không. Connector Drive chỉ trả văn bản OCR cho
  ảnh, còn tải về là base64 (0,3–1 MB) nên không ghi được vào `assets/figures/`; người dùng phải tải tay.
- Drive chỉ có 3 ảnh: DETR UA-DETRAC, DETR SoICT, RetinaNet UA-DETRAC. Mỗi ảnh là bảng 6 panel của trainer
  (loss tổng, regression, classification, learning rate, metric validation theo `global_iteration`).
  Không có ảnh của Faster R-CNN, FCOS, YOLO26m. Chưa đưa ảnh nào vào báo cáo.
- Cần kiểm: OCR trục x của ảnh RetinaNet UA-DETRAC có mốc đến 35000, trong khi bảng 5.1 ghi 15k bước cho lượt
  này; xác nhận lượt train thật dùng schedule nào trước khi ghi vào báo cáo.

### 2026-12-16 18:21 +0700 — Kiểm tra dữ liệu cho figure hội tụ (không sửa file nào)
- Yêu cầu: hỏi có figure tốc độ hội tụ giữa các model không. Tìm lại trong máy (Desktop, `VehicleDetection/outputs`)
  và toàn bộ Drive theo `training_history`, `training_curves`, `validation_metrics`, `vd-trained`.
- Kết quả: chỉ có `training_history.jsonl` của hai lượt DETR (UA-DETRAC b32/80k, SoICT b16/50k) và
  `training_curves.png` của RetinaNet UA-DETRAC (ảnh, không có số). Không có history của Faster R-CNN, FCOS,
  YOLO26m. Mốc dừng và val AP tốt nhất của bốn lượt (Faster R-CNN, YOLO26m × 2 dataset) có trong
  `docs/benchmark_usage.md` nhưng đó không phải đường cong. Figure 11 vẫn `--`.
- Cần xin Cường: `training_history.jsonl` (các dòng `event=validation`, `global_step`, `metrics.map`) của các run
  còn lại, nằm trong `vd-trained-models-v3.zip` (~1,09 GB, ở `result/` của Cường) hoặc output của notebook train trên Kaggle.
  Khi so sánh, trục x là số bước cập nhật và ghi batch size từng run (DETR b32/b16, các model khác b4).

### 2026-12-16 18:15 +0700 — Vẽ Figure 8 (AP theo nhóm xe giữa các model)
- Yêu cầu: "m có plot được cái figure nào giữa các model không". Chỉ Figure 8 (`fig:subgroup-comparison`)
  vẽ được: bốn model đều có đủ số nhóm kích thước/che khuất. Ba figure còn lại thiếu dữ liệu:
  accuracy–latency (latency FCOS/RetinaNet chưa hợp lệ, DETR đo trên GPU khác), hội tụ (chỉ có history
  của DETR), ví dụ xe nhỏ (cần chạy model trên frame thật).
- File: `scripts/make_subgroup_figure.py` (mới) sinh `assets/figures/subgroup_ap.tex` (TikZ) bằng cách đọc
  chính bảng `tab:ua-detrac-subgroups` trong `main.tex`, nên hình luôn khớp bảng; chạy lại bằng
  `python3 scripts/make_subgroup_figure.py` sau khi bảng đổi. Máy không có matplotlib/pgfplots nên dùng TikZ.
  `main.tex`: thay khung `--` của Figure 8 bằng `\input` và sửa caption (stride 10, số GT dưới nhãn nhóm).
- Màu: bốn slot đầu của palette đã kiểm định (blue, orange, aqua, yellow), đổi màu theo model, không theo hạng;
  nhãn giá trị trên mỗi cột làm mã hóa phụ vì ba màu nằm dưới tỉ lệ tương phản 3:1.
- Kiểm tra: build 22 trang, không lỗi, không overfull; xem PNG trang có hình và phóng to vùng nhãn.
- Còn `--`: Figure 9 (ví dụ xe nhỏ), Figure 10 (accuracy–latency), Figure 11 (hội tụ).

### 2026-12-16 18:11 (+0700) — Điền kết quả từ thư mục Drive của Cao Cường
- Yêu cầu: xem bảng kế hoạch mục 1–7 của Cường (ảnh chụp) và kiểm tra thư mục Drive `[DL] Results`,
  điền những gì có. Đọc cây thư mục qua connector Google Drive (chỉ đọc) và `summary.json` của lượt
  benchmark Kaggle T4 14/12.
- Sửa `main.tex` mục 5: thay số của ba model bằng số lượt T4 và điền thêm AP75, AP theo lớp, AP_S
  (SoICT), bảng nhóm xe đủ bốn model, bảng tốc độ (Faster R-CNN, YOLO26m đầy đủ; FCOS/RetinaNet chỉ
  tham số, GFLOPs). Viết lại đoạn mô tả UA-DETRAC và thêm hai đoạn nhận xét thuần số liệu (YOLO26m thấp
  chủ yếu do lớp others; che khuất nặng và xe nhỏ làm AP giảm mạnh). Sửa lỗi của lần điền 18:04: các dòng
  tiếp theo trong bảng nhóm xe thiếu `&` đầu dòng nên tên nhóm rơi sai cột.
- Kiểm tra: build 22 trang, không lỗi, không overfull; xem PNG các bảng 4, 5, 6, 8. Số trong script nhập
  tay từ `summary.json` (đối chiếu lại từng chuỗi với file) và từ JSON DETR; chưa có bước tự động đối chiếu.
- Còn mở: lượt benchmark stride 1 (56.167 frame) và lượt đo tốc độ cùng GPU; kết quả SoICT v2, bốn lượt
  xe nhỏ, history các run cho figure hội tụ.
- Việc tiếp theo: xin Cường các file còn thiếu ở trên; thống nhất lại bảng kế hoạch của Cường (xem nhận
  xét của người dùng trong phiên: mục leakage và so sánh NMS cần giảm mức khẳng định).

### 2026-12-16 18:04 (+0700) — Điền kết quả có sẵn từ nhánh của Cao Cường
- Yêu cầu: "xem thử branch của cao cường xem cái nào fill được kết quả rồi thì fill vào, còn lại
  thì để --". `git fetch` lại repo VehicleDetection (đã có nhánh mới `feat/benchmark-all-models`,
  `feat/faster-rcnn-from-scratch`, `feat/soict-v2-camera-split`, `refactor/*`; `dev` đã nhận Faster R-CNN,
  DETR và notebook benchmark). Đọc `docs/benchmark_usage.md`, README mục 5 và các HANDOFF của nhánh.
- Sửa `main.tex` mục 5: điền bảng UA-DETRAC, SoICT v1, nhóm xe, tốc độ theo bảng ở mục 4 của file này;
  đổi mọi ô kết quả còn trống và bốn khung figure từ `TBD` sang `--`. Sửa câu mô tả: kết quả UA-DETRAC
  hiện là lượt sơ bộ stride 10 (5.625 frame), không phải đủ 56.167 frame; thêm một đoạn nêu nguồn của
  từng cột và việc DETR thấp hơn nhiều. Conclusion vẫn `TBD`.
- Kiểm tra: build 22 trang, không lỗi, không overfull; xem trang có bảng qua PNG. Số liệu đối chiếu trực tiếp
  với `docs/benchmark_usage.md` và JSON DETR (số DETR sinh bằng script từ JSON, không nhập tay).
- Quyết định mở / cần người xác nhận: có dùng số DETR từ thư mục benchmark cục bộ (không nằm trong Git của Cường);
  có đưa RetinaNet vào bảng chính; số tay của ba model đầu chưa có file metrics gốc trong workspace.
- Việc tiếp theo: xin Cường file `*_test.report.txt` hoặc `summary.json` của lượt benchmark stride 1 để điền AP75,
  theo lớp, nhóm xe, latency; chờ artifact diagnostic SoICT v2 và bốn lượt xe nhỏ.

### 2026-12-16 17:50 (+0700) — Kiểm tra kết quả benchmark và bổ sung figure
- Đọc nhánh benchmark của Cao Cường và kiểm tra các đầu nhánh/PR trên remote
  của nhóm. Tài liệu có AP test cuối cho tám lượt, chưa có history theo bước
  trong các file được push hoặc output notebook lưu trong Git.
- Sinh biểu đồ AP xem trước ngoài báo cáo từ các số đã ghi trong tài liệu.
  Thêm hai figure TBD vào `main.tex` cho subgroup AP và validation AP theo
  optimiser update. Giữ số liệu trong báo cáo ở TBD theo yêu cầu trước đó.
- Kiểm tra: build PDF 22 trang, không tràn lề hoặc lỗi citation/tham chiếu.
  Xem biểu đồ riêng và bản dàn trang hai hình TBD mới.
- Việc tiếp theo: lấy history từng run từ archive/Kaggle. Dùng JSON benchmark
  cùng GPU sau cập nhật NMS cho biểu đồ accuracy–latency.

### 2026-12-16 17:43 (+0700) — Dọn chi tiết nội bộ khỏi báo cáo
- Theo yêu cầu người dùng, bỏ tên repo, nhánh, mã commit, link GitHub của
  nhóm và cờ CLI khỏi `main.tex`. Giữ các thông số huấn luyện, phép đo và
  những chỗ TBD trong báo cáo. Ghi nguồn và cách chạy ở mục 4 của handoff.
- Kiểm tra: build PDF 21 trang, không lỗi tham chiếu hay tràn lề. Kiểm văn
  bản trong PDF để xác nhận các chuỗi nội bộ đã được bỏ.

### 2026-12-16 17:37 (+0700) — Thiết kế lại Experiments theo bố cục Cường gửi
- Đối chiếu YAML, builder notebook và benchmark trên VehicleDetection `dev`
  tại `dc2ea4c`. Đưa preset, override notebook, cấu hình chọn checkpoint,
  stride, score floor và điều kiện đo vào mục 5.1 của `main.tex`.
- Viết lại mục 5 với UA-DETRAC đủ 56.167 frame, subgroup và hình crop minh
  hoạ, SoICT v1, diagnostic camera-disjoint, timing trên cùng GPU có DETR
  và bản NMS cập nhật, cùng bốn lượt cải thiện đang train.
- Để toàn bộ số liệu bảng, hình kết quả và Conclusion ở TBD theo yêu cầu.
  Giữ RetinaNet làm đối chứng bổ sung trong bảng tốc độ. Dùng AP gap SoICT
  như chênh lệch protocol và nêu giới hạn một detector, một camera test.
- Kiểm tra: build PDF 21 trang bằng pdflatex/BibTeX, xem bố cục các bảng
  và hình trong mục 5. Xác nhận sáu bảng và hai hình kết quả chỉ có TBD,
  không có box tràn lề hoặc tham chiếu/citation chưa phân giải.
- Việc tiếp theo: thu effective config, checkpoint và metrics để điền bảng
  và hình sau khi nhóm chốt.

### 2026-12-16 17:19 (+0700) — Mở rộng lý thuyết detector và bổ sung hình dataset
- Theo yêu cầu người dùng, viết lại mục 4.2 của `main.tex` với năm tiểu mục.
  Bổ sung FPN, cơ chế dự đoán, gán nhãn, loss và suy luận, cùng sơ đồ YOLO26m
  và hình so sánh hồi quy box RetinaNet–FCOS. Bỏ chữ nghiêng nhấn thuật ngữ
  trong phần định nghĩa và evaluation groups.
- Thêm ảnh UA-DETRAC và SoICT trong `assets/figures/`, figure hai panel ở mục
  3.3 và nguồn tương ứng trong `references.bib`. Nguồn, lựa chọn hình và mức
  xác minh nằm ở mục 7 của handoff.
- Kiểm tra: build PDF 19 trang bằng pdflatex/BibTeX, xem các trang có ảnh và
  sơ đồ mới, kiểm tra tham chiếu, citation và mục lục. Không có box tràn
  lề hoặc citation chưa phân giải. Còn cảnh báo font bìa tiếng Việt của mẫu cũ.
- Việc tiếp theo: các thí nghiệm và đối chiếu tài liệu còn mở ở mục 9.

### 2026-12-16 17:05 (+0700) — Rà soát docs và viết tiếp báo cáo
- Đọc tài liệu workspace, proposal, tài liệu trên VehicleDetection dev tại dc2ea4c
  và đối chiếu các nhánh liên quan theo yêu cầu đọc docs để viết báo cáo.
- Sửa Introduction, Background và Methodology trong main.tex theo trạng thái
  code hiện tại. Viết Experiments và Conclusion bằng tiếng Anh với nguồn kết
  quả nêu ở mục 4. Gộp demo chu kỳ đèn vào Experiments.
- Bảng AP sơ bộ dùng test report được ghi lại trong docs và JSON DETR. Bảng
  latency, VRAM, occlusion được sinh từ JSON DETR. SoICT v1 là seen-camera,
  có mô tả thiết kế v2. Các ứng viên ablation chưa được chạy.
- Kiểm tra: build PDF 16 trang bằng pdflatex/BibTeX. Kiểm tra sơ đồ và các
  bảng trên bản render, đối chiếu lại số liệu với nguồn. Không có tham chiếu
  hoặc citation chưa phân giải. Còn cảnh báo font tiếng Việt của mẫu bìa.
- Việc tiếp theo: xem mục 9.

### 2026-12-14 23:29 (+07) — Viết handoff và quy tắc cập nhật
- Yêu cầu: "viết handoff đi", sau đó "mỗi khi làm xong cái gì đều phải cập nhật handoff gồm thời
  gian, chỉnh sửa, …, ghi vào agents.md".
- Tạo `HANDOFF.md` (file này). Thêm quy tắc cập nhật handoff vào `AGENTS.md` mục 9, và một dòng trỏ tới `HANDOFF.md` này ở mục 3.
- Kiểm tra: chỉ là tài liệu Markdown, không build lại LaTeX. Số `\tbd{}` (20) và danh sách ở
  mục 6 được đếm bằng script trên `main.tex` ngay trước khi viết.
- Việc tiếp theo: xem mục 9.

### 2026-12-14 (trước 23:29) — Gộp mục 2.2–2.5 của Related Work
- Yêu cầu: "2.2, 2.3, 2.4, 2.5 ko gộp lại được à". Gộp thành `\subsection{Small Objects,
  Occlusion and the Traffic Setting}` với 4 đoạn `\paragraph`; nội dung giữ nguyên.
- File: `main.tex` (mục 2). Label cũ `sec:rw-small`, `sec:rw-occlusion`, `sec:rw-traffic`,
  `sec:rw-control` bỏ vì không nơi nào tham chiếu. Backup: `main.before-merge-rw.tex` trong scratchpad của phiên.
- Kiểm tra: build lại 15 trang, không lỗi, không citation undefined.

### 2026-12-14 (trước 23:29) — Bỏ mục 4.6 "From Detection to Counting"
- Yêu cầu: "cái 4.6 bỏ đi". Xóa mục đó ở cuối Methodology (gồm mô tả demo chu kỳ đèn).
- File: `main.tex`. Kiểm tra: build 15 trang, không lỗi. Các chỗ còn nhắc đếm xe/đèn xem mục 8; chưa sửa vì chưa có quyết định.

### 2026-12-14 (trước 23:29) — Cập nhật Methodology theo repo code thật
- Yêu cầu: người dùng chỉ ra có thể đọc repo `VehicleDetection` (nhánh `dev` và các nhánh khác) để viết.
  Đọc repo bằng `git clone` public vào thư mục tạm, chỉ đọc, không chạy code.
- Sửa 18 chỗ trong `main.tex` (mục 3.3, 3.4, 4.1–4.6 cũ): trả lời `\tbd` về quy tắc nhóm của
  evaluator; sửa định nghĩa xe nhỏ (ngưỡng COCO là chính) và che khuất (tính từ vùng overlap, D5);
  điền split, số frame/box, recipe hiện có, cách đo tốc độ, thông tin SoICT (chưa xác minh).
  Nguồn từng số liệu: bảng ở mục 4 của file này.
- Phát hiện cần báo cho nhóm: DETR chưa hội tụ, Faster R-CNN chỉ là adapter, có RetinaNet thứ năm,
  khởi tạo và ngưỡng confidence không đồng nhất (mục 5).
- Kiểm tra: build 15 trang, không lỗi; xem trang Bảng 2 qua PNG. Chưa kiểm số liệu với dữ liệu thật.

### 2026-12-14 (sớm hơn trong phiên) — Viết Mục 1–4 và bib
- Viết Introduction, Related Work, Background and Problem Definition, Methodology; thêm 4 figure
  kiến trúc vào `assets/figures/`; tạo `references.bib` (22 entry) và chuyển sang BibTeX; dọn hết
  nội dung CarRacing cũ; bỏ trang abstract. Chi tiết nguồn và mức xác minh: mục 7.

## 11. Ràng buộc phải giữ (từ AGENTS.md và người dùng)

- Không bịa citation, DOI, kết quả hay hyperparameter. Tách số trong paper gốc khỏi số tự tái lập;
  không xếp hạng số khác dataset/split/phần cứng như cùng một benchmark.
- Không khẳng định novelty, SOTA hay quan hệ nhân quả khi chưa có bằng chứng. Kết quả không cải thiện vẫn phải phân tích.
- Không dùng test để chọn cấu hình; theo dõi mọi lần dùng test.
- Không hard-code đường dẫn cá nhân. Không đưa dataset/weights/output lớn vào Git.
- Latency detector khác latency toàn pipeline. Số xe trong frame khác lưu lượng qua vạch, khác hàng chờ.

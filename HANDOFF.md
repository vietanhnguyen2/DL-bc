# Handoff — báo cáo LaTeX (`main.tex`)

Cập nhật lần cuối: 2026-12-14. File này ghi **đã làm gì, đang ở đâu, làm gì tiếp** cho
báo cáo trong thư mục này. Nó không thay thế `docs/HANDOFF.md` của repo code
(https://github.com/vietanhnguyen2/VehicleDetection), nơi ghi tiến độ train/đánh giá.
`AGENTS.md` trong thư mục này là bản local, có thể lệch bản trong repo; kiểm tra trước khi dựa vào.

## 1. Trạng thái nhanh

- Báo cáo đề tài *Real-Time Vehicle Detection and Counting for Adaptive Traffic Signal
  Control*, viết bằng tiếng Anh, người dùng trao đổi bằng tiếng Việt.
- **Đã viết:** Mục 1 Introduction, 2 Related Work, 3 Background and Problem Definition,
  4 Methodology. Build ra 15 trang, không lỗi, không citation undefined.
- **Chưa viết:** Mục 5 Experiments và 6 Conclusion. Người dùng mới yêu cầu đến hết Methodology.
- **Chưa có số liệu thực nghiệm nào** trong báo cáo, và không được bịa. Repo chưa có kết quả
  test nào dùng được (xem mục 5 về DETR).
- Còn **20 chỗ `\tbd{...}`** (chữ đỏ) trong `main.tex`, xem mục 6. Khi nộp phải về 0.
- Chưa commit gì. Git ở nhánh `main`, `main.tex`, `main.pdf`, `references.bib` đã sửa và
  `assets/figures/*.pdf` chưa được track.

## 2. File và cách build

| File | Vai trò |
| --- | --- |
| `main.tex` | Toàn bộ báo cáo, một file. Preamble giữ từ mẫu gốc, thêm `xcolor`, `tikz` và macro `\tbd{}` |
| `references.bib` | BibTeX, style `unsrt`. Đầu file có ghi chú: nhiều entry viết từ trí nhớ, cần xác minh |
| `assets/figures/` | 4 figure kiến trúc lấy từ file nguồn arXiv của paper gốc (xem mục 7) |
| `.vscode/settings.json` | LaTeX Workshop: recipe `pdflatex + bibtex`, PDF mở cạnh bên (đã validate JSON) |

Build thủ công: `pdflatex` → `bibtex main` → `pdflatex` ×2 (chỉ có `bibtex` trên máy này,
không có `biber`/`latexmk`). Máy không có `pdftoppm`/`pdftotext`; muốn xem một trang PDF thì
dùng wrapper `pdfpages` + `gs -sDEVICE=png16m` rồi đọc PNG.

Một công cụ format bên ngoài từng tự sửa `main.tex` trong lúc làm việc; nếu file thay đổi mà
mình không làm, đọc lại trước khi sửa.

## 3. Cấu trúc báo cáo

Thể loại đã thống nhất: **nghiên cứu so sánh/benchmark có phần related work sâu như survey**,
chưa đề xuất phương pháp mới. Không dùng danh sách RQ1, RQ2 trong Introduction (người dùng
yêu cầu viết theo kiểu các survey thật). Related Work đứng trước Background.

```text
1 Introduction            1.1 Background and Motivation · 1.2 Related Surveys and Objectives · 1.3 Contributions
2 Related Work            2.1 Detector Families (Bảng 1) · 2.2 Small Objects, Occlusion and the Traffic Setting
                          (gộp từ 4 mục cũ thành 4 đoạn \paragraph) · 2.3 Summary
3 Background and Problem  3.1 Object Detection · 3.2 Evaluation Metrics · 3.3 Datasets · 3.4 Problem Definition
4 Methodology             4.1 Study Design (Hình 1, sơ đồ TikZ) · 4.2 Detectors (Bảng 2 + 4 figure)
                          4.3 Data and Pre-processing · 4.4 Training Protocol (Bảng 3) · 4.5 Evaluation Protocol
5 Experiments             CHƯA VIẾT (gộp Experimental Setup + Results + Discussion thành một mục)
6 Conclusion              CHƯA VIẾT
```

Quyết định về cấu trúc do người dùng chốt trong phiên này: bỏ trang abstract; bỏ mục
Organization; gộp objectives và gap thành một mục; gộp Experimental Setup với Results and
Discussion thành "Experiments"; bỏ mục "From Detection to Counting" (từng là 4.6); gộp các
mục 2.2–2.5 cũ thành một.

## 4. Nguồn sự thật của các con số trong báo cáo

Các số liệu về project lấy từ repo public, đọc ngày 2026-12-14 bằng `git clone` (không cần
đăng nhập). Head các nhánh lúc đọc: `dev` 7122306, `feat/detr-from-scratch` ddb9792,
`feat/retinanet-from-scratch` 2ce10ba, `feat/model-benchmark` 9f7782e.

| Nội dung trong báo cáo | Nguồn trong repo |
| --- | --- |
| 4 lớp, split 52/8/40 video, 6.731/1.501/56.167 frame, nhóm xe nhỏ/che khuất (D1–D8) | `docs/dataset.md` mục "Quyết định dữ liệu v1", `configs/ua_detrac_split.json` |
| Quy tắc nhóm trong evaluator (GT ngoài nhóm bị ignore, FP ở nhóm size/che khuất) | `src/evaluation/metrics.py`, `src/evaluation/ignore.py` (trên `dev`) |
| Recipe FCOS/YOLO26m (SGD/MuSGD lr 0,005, 15.000 iter, seed 42) | `configs/experiments/fcos_r50_fpn.yaml`, `yolo26m.yaml` |
| Recipe và kiến trúc DETR (AdamW, 20.000 iter, 6+6 lớp, 100 query, DC5) | nhánh `feat/detr-from-scratch`: `configs/experiments/detr_r50.yaml`, `src/models/detr/` |
| Cách đo tốc độ (batch 1, warm-up 20, có synchronize, không tính đọc JPEG) | nhánh `feat/model-benchmark`: `docs/benchmark_usage.md`, `src/evaluation/model_benchmark.py` |
| SoICT: 4 lớp, 4.804/1.407/681 ảnh, 1280×720, xe máy ~66% | **chỉ từ comment trong** `configs/experiments/fcos_r50_fpn_soict.yaml` |
| Logic đèn (2 pha, 10/60/2/3/1 s) | `src/traffic/controller.py`. Mô tả này đã bị xóa khỏi báo cáo cùng mục 4.6 |

Các nhánh `detr-from-scratch`, `retinanet-from-scratch`, `model-benchmark` **chưa merge vào
`dev`**. Báo cáo nói rõ điều đó ở những chỗ liên quan; cập nhật khi merge.

## 5. Điều cần biết về trạng thái code (ảnh hưởng nội dung báo cáo)

- **DETR chưa hội tụ:** lượt baseline UA-DETRAC dừng ở 12.000 iteration với mAP val ≈ 0,01%.
  Nguyên nhân chưa xác định. Không đưa số DETR vào báo cáo cho đến khi giải quyết.
- **Faster R-CNN** trên `dev` chỉ là adapter Torchvision (ResNet-50-FPN v2, pretrained COCO), chưa
  có bản tự viết. Quyết định của dự án (2026-12-03) là tự viết cả bốn model.
- **RetinaNet** là model thứ năm (một thành viên làm, ngoài proposal). Chưa quyết định có vào so sánh.
- **Khởi tạo không đồng nhất:** FCOS UA-DETRAC không pretrained; FCOS SoICT dùng backbone
  ImageNet; YOLO26m dùng backbone COCO (lớp 0–10); DETR dùng backbone ImageNet. Báo cáo ghi đây
  là yếu tố gây nhiễu.
- **Ngưỡng confidence khi đánh giá khác nhau:** 0,05 (FCOS, Faster R-CNN, DETR) và 0,001 (YOLO26m).
- Evaluator tính precision/recall? **Không**: chỉ AP, AP50, AP75, AR@100 và AP theo lớp/nhóm.
- Nhóm xe trên SoICT: chỉ có nhóm kích thước (không có thuộc tính che khuất). Evaluator không
  tính nhóm illumination.

## 6. Danh sách `\tbd{}` còn lại (20)

Tìm bằng `grep -n "tbd{" main.tex`. Phân loại:

**Quyết định chỉ nhóm chốt được:** mục tiêu so sánh (recipe riêng / cùng compute / cùng latency);
RetinaNet có vào so sánh không; backbone cuối của Faster R-CNN và khởi tạo của nó; stride train
5 hay 10; cách dùng hai dataset (train riêng, gộp nhãn, đánh giá chéo); độ phân giải đầu vào;
recipe và ngân sách tuning từng model; số seed; một ngưỡng confidence chung; có chuẩn hóa
ngưỡng kích thước giữa UA-DETRAC (960×540) và SoICT (1280×720) không.

**Phụ thuộc code chưa xong:** cập nhật khi Faster R-CNN tự viết và DETR được merge; DETR chưa hội tụ.

**Cần kiểm dữ liệu:** số liệu SoICT đối chiếu với trang Kaggle; frame của cùng một camera có nằm
ở nhiều split của SoICT không (tên file có dạng `cam_01_00785_...`).

**Ghi chú tự kiểm (không nên nằm đỏ trong bản cuối):** đối chiếu `pycocotools` với bản tính nhóm
của project trên cùng prediction; có thêm precision/recall tại ngưỡng cố định không; có thêm nhóm illumination không.

Đề xuất đã nêu với người dùng, chưa làm: chuyển nhóm cuối sang `TODO.md`, và gom nhóm đầu thành
một danh sách kèm giá trị đề xuất (ví dụ stride 10, 3 seed, ngưỡng confidence 0,001) để nhóm duyệt một lần.

## 7. Độ tin cậy của nguồn và figure

- 5 entry cốt lõi (`Ren2015FasterRCNN`, `Tian2019FCOS`, `Carion2020DETR`, `Redmon2016YOLO`,
  `Wen2020UADETRAC`) **viết từ trí nhớ**, chưa đối chiếu bản gốc; thiếu DOI/volume/pages.
- `Mathur2024VehicleCounting` chỉ có họ tác giả; cần tên đầy đủ và tên hội nghị.
- `Jocher2026YOLO26` dựa trên trang tài liệu Ultralytics; **bài arXiv của YOLO26 chưa được mở**.
  Mọi mô tả YOLO26 (head một-một, ProgLoss, STAL, MuSGD) cần ghi là "theo tài liệu của framework".
- Các tài liệu related work khác (FPN, Deformable DETR, SAHI, SODA-D, Repulsion Loss,
  CrowdDet, Soft-NMS, các survey) mới được đọc qua abstract/introduction. Câu nhận định về
  survey khác chỉ nằm trong phạm vi đó.
- **Chưa có chiến lược tìm kiếm** (nguồn, từ khóa, khoảng thời gian, tiêu chí đưa vào/loại) ở
  Related Work, trái với AGENTS.md mục 6. Có `% TODO` tại `main.tex` (mục 2 và mục 1.2).
- Bốn figure ở `assets/figures/` là hình của paper gốc (Faster R-CNN, FCOS, DETR, YOLO v1),
  caption đã ghi "reproduced from". Cần kiểm tra quy định của trường/hội nghị về dùng lại hình
  trước khi nộp. YOLO26m chưa có figure kiến trúc đã xác minh.
- SoICT chưa đọc được tự động (trang Kaggle render bằng JS).

## 8. Điểm chưa nhất quán đã biết

- Sau khi bỏ mục 4.6, báo cáo vẫn nhắc đếm xe/đèn: ô "Counting (planned)" trong Hình 1; vài câu
  trong Introduction (khoảng dòng 183–208) và Problem Definition ("what the detection results
  imply for counting"); định nghĩa frame-level count, flow count, queue length ở mục 3.4;
  đoạn "From detection to counting and control" trong Related Work. **Người dùng chưa quyết định**
  bỏ hẳn phần này hay giữ phần liên hệ ngắn. Proposal và AGENTS.md vẫn nêu đếm xe và điều khiển
  đèn thích ứng, nên bỏ hẳn cần nhóm đồng ý.
- Thứ tự Contributions đã đề xuất đổi (benchmark và phân tích lỗi trước taxonomy), chưa làm.
- Methodology viết "meant to be implemented from scratch" cho cả bốn model; sửa khi Faster R-CNN và DETR có bản chính thức.

## 9. Việc tiếp theo

1. Hỏi người dùng: hướng xử lý đếm xe/đèn (mục 8) và danh sách quyết định ở mục 6.
2. Viết Mục 5 Experiments, chỉ khi có kết quả thật; nếu chưa có, viết khung với bảng/hình
   chưa điền và ghi rõ. Mọi bảng phải sinh từ metrics đã lưu, không nhập tay.
3. Viết Mục 6 Conclusion theo đúng phần đã chứng minh, kèm limitations.
4. Xác minh `references.bib` (mục 7) và thêm chiến lược tìm kiếm vào Related Work.
5. Dọn `\tbd{}` về 0; sửa mục 8; commit vào git (tạo nhánh theo `CONTRIBUTING.md` nếu đưa vào repo code).

## 10. Nhật ký

Quy tắc ghi: xem `AGENTS.md` mục 9 ("Cập nhật handoff sau mỗi việc"). Mới nhất ở trên cùng.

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

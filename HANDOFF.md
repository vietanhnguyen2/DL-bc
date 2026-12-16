# Handoff — báo cáo LaTeX (`main.tex`)

Cập nhật lần cuối: 2026-12-16. File này ghi **đã làm gì, đang ở đâu, làm gì tiếp** cho
báo cáo trong thư mục này. Nó không thay thế `docs/HANDOFF.md` của repo code
(https://github.com/vietanhnguyen2/VehicleDetection), nơi ghi tiến độ train/đánh giá.
`AGENTS.md` trong thư mục này là bản local, có thể lệch bản trong repo; kiểm tra trước khi dựa vào.

## 1. Trạng thái nhanh

- Báo cáo tiếng Anh về *Real-Time Vehicle Detection and Counting for Adaptive Traffic Signal Control*.
- Mục 5 theo bố cục Cường gửi. Mục 5.1 ghi thiết lập từ VehicleDetection dev
  và các override của benchmark. Các mục sau mô tả đối chứng và quy trình đo.
  Bảng và hình kết quả ở trạng thái TBD theo yêu cầu, Conclusion chờ kết quả.
- Mục 3 có ảnh mẫu từ UA-DETRAC và SoICT. Mục 4.2 trình bày nguyên lý, gán nhãn,
  loss và suy luận của từng detector, kèm sơ đồ YOLO26m và hình so sánh anchor
  của RetinaNet với hồi quy theo điểm của FCOS.
- Các vị trí TBD dành cho kết quả trong mục 5 và kết luận. Bảng thiết lập và
  hình minh hoạ dữ liệu/kiến trúc dùng các thông tin đã xác minh.
- Mục 5.3 và mục 5.5 có thêm khung hình subgroup AP và quá trình hội tụ.
  Biểu đồ AP sơ bộ của bốn model được xuất riêng để xem trước.
- Nhánh báo cáo là `main`. Chưa tạo commit cho lần cập nhật 2026-12-16.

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

### 2026-12-16 19:10 (+0700) — Rút gọn thêm mục 4.5
- Chỉ sửa mục Evaluation Protocol trong `main.tex` theo yêu cầu. Giữ cách
  tính điểm và chia nhóm, dẫn sang 5.1 và 5.5 cho ngưỡng và cách đo.
  TeXcount ghi nhận phần thân mục 4.5 giảm từ 419 xuống 241 từ.
- Build lại `main.pdf` bằng pdfLaTeX và BibTeX (21 trang), xem trang in 13,
  kiểm tra phần còn lại của nguồn không đổi. Không có tràn lề hay tham chiếu
  chưa xác định. Không đổi thí nghiệm, bước tiếp theo vẫn theo mục 9.

### 2026-12-16 19:02 (+0700) — Rút gọn các mục 4.3–4.5
- Theo yêu cầu, sửa ba mục trong `main.tex` bằng tiếng Anh B1 theo văn phong
  bản thảo. Giữ số liệu, quy tắc chia tập, đánh giá và đo tốc độ. Mục 4.4
  dẫn sang mục 5.1 cho cấu hình mặc định. Không đổi thiết kế thí nghiệm.
- TeXcount ghi nhận phần thân giảm từ 1.166 xuống 825 từ. Đã build lại
  `main.pdf` bằng pdfLaTeX và BibTeX (21 trang), xem trang in 12–13,
  kiểm tra tiêu đề, nhãn và phạm vi chỉnh sửa. Không có lỗi tràn lề hay
  tham chiếu chưa xác định. Còn cảnh báo font và khoảng cách ngoài ba mục.
- Chỉ cập nhật văn bản và nhật ký này, không chạy benchmark. Bước tiếp
  theo của báo cáo vẫn theo mục 9.

### 2026-12-16 18:58 (+0700) — Lưu nhận xét vào Markdown
- Tạo [REPORT_REVIEW.md](REPORT_REVIEW.md) theo yêu cầu, gồm đánh giá,
  thứ tự ưu tiên, ví dụ sửa câu và nguồn đã đối chiếu ở lượt review trước.
  Bỏ qua phần TBD. Chỉ thêm mục nhật ký này vào `HANDOFF.md`.
- Kiểm tra 29 liên kết nội bộ và số cột của 6 bảng Markdown, đều đạt.
  Không sửa LaTeX hay build lại PDF. Các đề xuất chờ nhóm lựa chọn.

### 2026-12-16 18:52 (+0700) — Nhận xét phần đã viết, bỏ qua TBD
- Đọc `main.tex`, `references.bib` và kiểm tra văn bản PDF. Chỉ cập nhật
  nhật ký trong `HANDOFF.md`, chưa sửa báo cáo, build lại hay chạy thí nghiệm.
- Đối chiếu [SAHI, bảng 1 và 2](https://arxiv.org/pdf/2202.06934#page=3).
  Bảng 1 dùng AP50 trên VisDrone, số FCOS trong phần diễn giải không khớp
  với phép trừ trong bảng. Bảng 2 cho xView dùng thêm fine-tuning.
  [YOLO26, mục 3.2.1](https://arxiv.org/html/2606.03748v1#S3.SS2.SSS1)
  và [tài liệu Ultralytics](https://docs.ultralytics.com/models/yolo26/)
  mô tả hai mặc định khác nhau. Nên ghi rõ nhánh suy luận của nhóm.
- Đề xuất sửa trích dẫn, làm rõ cách tính số xe cho demo và tách cấu hình
  tham khảo khỏi quy trình thực nghiệm. Nhóm chưa chốt thay đổi nào.

### 2026-12-16 18:42 (+0700) — Đọc và tóm tắt repo báo cáo
- Theo yêu cầu tóm tắt, kiểm tra danh sách file trên nhánh `edit` và đối chiếu
  `main.tex` với handoff. Các bảng kết quả và kết luận vẫn để TBD.
- Chỉ thêm mục nhật ký này vào `HANDOFF.md`. Không build lại PDF, chạy
  benchmark hay thêm số liệu hoặc quyết định mới.
- Việc tiếp theo là thu kết quả trên cùng tập frame và GPU theo mục 9.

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

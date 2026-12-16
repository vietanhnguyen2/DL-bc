# Cần xác nhận trước khi chốt báo cáo

Ghi dần trong lúc sửa `main.tex` (bắt đầu 2026-12-16). Làm một lượt ở cuối.

## Số liệu và cấu hình

1. **Bảng 2 (Datasets)**: SoICT ghi "7 traffic cameras in Vietnam". Số 7 lấy từ audit ở mục 4.3, "Vietnam" là suy luận.
2. **DETR**: không có `resolved_config.json` của run UA-DETRAC; run SoICT không ghi dừng ở bước nào (Bảng 5 đang ghi "not archived" / "up to 50k"). Hỏi người train DETR.
3. ~~Mục 4.4~~ Đã đối chiếu `resolved_config.json` của 8 run (Faster R-CNN, FCOS, RetinaNet, YOLO26m × 2 dataset): weight decay 1e-4, AMP bật, flip 0.5, colour jitter 0.8 với brightness/contrast/saturation 0.2. Khớp báo cáo. Còn DETR chưa kiểm (xem mục 2).
4. **UA-DETRAC test**: mọi kết quả dùng 1/10 frame (5.625 frame). Có chạy full 56.167 frame không, hay giữ subset và ghi là giới hạn?
5. ~~"0.44%"~~ Đã kiểm lại từ 40 XML test: 3.005/675.774 box (full test) và 302/68.401 (1/10 frame) chồng box GT khác với IoU > 0.5, đều 0.44%. Khớp báo cáo.
6. ~~RetinaNet trong Hình 8, 9~~ Đã thêm RetinaNet (xám) vào Hình 8, 9; số lấy từ `exp05_retinanet_r50_fpn.json`, ghi vào `assets/data/ua_detrac_*.json`. Bảng 7, 8 cũng đã có RetinaNet.

## Nội dung còn thiếu

7. **Cải tiến cho xe nhỏ** (mục 5.5): đã bỏ `\tbd`, viết đầy đủ 4 phương án triển khai (`FCOS P2--P6`, `RetinaNet small anchors + GIoU`, `Faster R-CNN small anchors + GIoU/NWD + scale jitter`, `YOLO26m CIoU/NWD + scale jitter`), công thức NWD và `Table~\ref{tab:small-vehicle-improvements}` đối chiếu baseline SoICT v2; còn cột `Improved` để `--` chờ kết quả train GPU.
8. ~~**Demo đếm xe / chia pha đèn**~~ Đã hoàn thiện mục 5.6 (luồng web 4 hướng, vùng đếm toàn khung hình, ngưỡng $\tau=0.4$, số frame, công thức chia xanh, ví dụ chu kỳ 86s trong `Table~\ref{tab:demo-cycle}` và 3 ảnh chụp từ video GPU YOLO26m trong `Figure~\ref{fig:demo-gui}`), đồng thời bổ sung vào mục 1.3 Contributions.
9. ~~Hình ví dụ xe nhỏ~~ Đã làm Hình 10 (4 frame test, 4 detector), script `scripts/make_small_vehicle_examples.py`, dữ liệu `assets/data/small_vehicle_examples.json`. **Thiếu DETR**: cả 3 file `result/detr/ua_detrac/*.pth` trên máy bị tải dở (không mở được), thư mục `detruadeetract` trên Drive trống. Cần người train DETR gửi lại `best_weights.pth` UA-DETRAC.
10. **Hình đường hội tụ validation** (Hình 13 cũ, khung trống) đã bỏ. `training_history.jsonl` của cả 8 run chính (trừ DETR) có ở `VehicleDetection/result/kaggle_models/`, nên vẽ lại được nếu muốn.
11. **Đo lại tốc độ** (tuỳ chọn): FCOS/RetinaNet với GPU NMS; DETR trên T4.
12. **Abstract**: đã bỏ theo yêu cầu (giữ quyết định "bỏ trang abstract" trong `HANDOFF.md`). **Conclusion** đã viết (khoảng 250 từ).

## Tài liệu tham khảo

13. **SAHI**: đã bỏ các con số 6.8/5.1/5.3% (review nói không khớp bảng gốc). Muốn giữ số thì lấy đúng cặp cấu hình từ bảng của paper.
14. **references.bib**: Mathur et al. mới có họ tác giả; một số bài dùng arXiv sơ bộ. Kiểm tra với bản xuất bản chính thức.
15. **Related Work**: TODO ghi chiến lược tìm kiếm (nguồn, từ khoá, ngày, tiêu chí) và đọc toàn văn các survey.

## Hình thức

16. Trang bìa: `\author` có 6 người nhưng bìa chỉ in 5 (thiếu Nguyễn Đức Anh, MSSV 20235890); cần email của bạn ấy để thêm. (`\date{March 3, 2025}` sai nhưng không được in ra vì bìa tự dựng; tiêu đề bìa hiện không bị ngắt "Sig-nal".)
17. ~~`citecolor=green`~~ Đã đổi citation và URL sang xanh navy (`blue!60!black`).
18. ~~Khoảng trắng do float~~ Đã nới tham số float trong preamble và thu nhỏ hình Faster R-CNN; hết trang chỉ chứa float.

## File đã đổi ngoài main.tex (chưa commit)

19. `.vscode/settings.json`: `/Library/TeX/texbin/pdflatex` → `pdflatex` (để build trên WSL).
20. `scripts/make_figures.py` + `assets/figures/accuracy_latency.pdf`: DETR vẽ marker rỗng "other GPU", thêm vạch 25 FPS.

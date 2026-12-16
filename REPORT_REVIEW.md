# Nhận xét báo cáo đồ án Vehicle Detection

**Bản đọc ngày 16/12/2026** · [Báo cáo PDF](main.pdf) · [Mã nguồn LaTeX](main.tex) · [Tài liệu tham khảo](references.bib)

Phạm vi đánh giá gồm nội dung đã viết và thiết kế thí nghiệm. Các phần TBD được bỏ qua. Việc đối chiếu với bài báo gốc chỉ bao gồm một số nhận định trong Related Work.

**Nhận xét chung.** Phần mạnh nhất là cách nhóm giải thích từng detector và phân tích cách chia dữ liệu SoICT. Điểm cần cải thiện nhất là mối liên hệ giữa câu hỏi nghiên cứu, thí nghiệm và ứng dụng điều khiển đèn. Người đọc đã biết mô hình dự đoán hộp như thế nào, nhưng vẫn khó hình dung một dự đoán sai có thể ảnh hưởng đến chu kỳ đèn ra sao.

## 1. Thứ tự ưu tiên

| Ưu tiên | Việc cần làm | Công sức dự kiến |
|---|---|---|
| 1 | Viết lại các câu dạng mệnh lệnh trong mục 5 | Ít |
| 2 | Làm rõ đóng góp và câu hỏi nghiên cứu ở mục 1 | Ít |
| 3 | Sửa trích dẫn và định nghĩa kỹ thuật ở mục 2–4 | Vừa |
| 4 | Giải thích cách demo chuyển số xe thành thời gian đèn xanh | Vừa |
| 5 | Phân biệt cấu hình tham khảo và cấu hình thực tế của mỗi mô hình | Vừa |
| 6 | Phân tích đồng thời kích thước và mức che khuất | Vừa nếu đã lưu đủ dự đoán và nhãn |
| 7 | Bổ sung nghiên cứu về camera giao thông cố định | Vừa |
| 8 | Chỉnh bìa, màu trích dẫn và cách trình bày hình | Ít |

## 2. Những điểm nên giữ

- [Mục 4.2](main.tex#L523) giải thích cách gán nhãn, tính loss và suy luận của từng detector. Các đoạn liên hệ bước lưới dự đoán với xe nhỏ giúp người đọc hiểu lý do chọn thí nghiệm.
- [Mục 4.3](main.tex#L790) chỉ ra rằng ảnh train và test của SoICT v1 có thể chỉ cách nhau một frame. Đây là lý do cụ thể để kiểm tra khả năng tổng quát sang camera mới.
- [Mục 3.4](main.tex#L463) phân biệt số xe trong một frame, lưu lượng qua vạch và số xe đang chờ. Nên giữ cách phân biệt này xuyên suốt phần demo.
- [Mục 4.5](main.tex#L843) nêu rõ những bước được tính vào độ trễ, dùng cả hai cách chia kích thước xe và giải thích giới hạn của nhãn che khuất.
- [Mục 4.1](main.tex#L485) giới hạn kết luận theo từng cấu hình đã huấn luyện. Điều này đặc biệt quan trọng khi các mô hình khác nhau về backbone, dữ liệu tiền huấn luyện và ngân sách train.

## 3. Các điểm nên sửa trước

### 3.1. Chuyển mục Experiments sang văn phong báo cáo

Nhiều câu trong mục 5 đang hướng dẫn người đọc chạy thí nghiệm. Nên viết rõ nhóm đã làm gì, quy trình quy định điều gì và việc nào còn là kế hoạch. Các câu tiếng Anh dưới đây là gợi ý, cần chọn thì theo tiến độ thực tế.

| Vị trí | Cách viết hiện tại | Cách viết đề xuất |
|---|---|---|
| [5.1](main.tex#L957) | Record the training configuration… | For each run, we record the training settings, seed, initial weights and validation history. |
| [5.4.1](main.tex#L1096) | Evaluate the four detectors… | We evaluate the four detectors on the 681 images in the original SoICT test set. |
| [5.4.2](main.tex#L1122) | Use the same representative detector… | Both runs use the same detector, initial weights and training settings. |
| [5.6.1](main.tex#L1231) | Compare four additional training runs… | We plan to compare each of the four variants with its matched baseline. |
| [5.6.2](main.tex#L1263) | Interpret the SoICT leakage diagnostic… | The SoICT comparison covers one detector and one held-out test camera. |

### 3.2. Làm rõ đóng góp và câu hỏi nghiên cứu

[Mục 1.3](main.tex#L186) hiện tập trung vào quy trình đánh giá. Nên nêu rõ hơn phần nhóm tự xây dựng, cách kiểm tra dữ liệu và phạm vi của demo. Có thể dùng đoạn sau làm bản nháp tiếng Anh.

> We implement five detectors in PyTorch and use a shared training and evaluation framework. We design a benchmark to compare accuracy, speed and memory use on two traffic datasets. On UA-DETRAC, we study errors by vehicle size and occlusion. On SoICT, we examine how the choice of camera split affects the comparison. Our demo uses the mean number of detected vehicles per frame to estimate demand on each approach to an intersection.

Cuối phần Introduction, có thể thêm bốn câu hỏi để người đọc biết mỗi thí nghiệm trả lời vấn đề nào.

| ID | Câu hỏi đề xuất | Mục liên quan |
|---|---|---|
| RQ1 | How do the selected detectors compare in accuracy, inference speed and memory use? | 5.2, 5.4, 5.5 |
| RQ2 | How does detection performance vary with vehicle size and occlusion? | 5.3 |
| RQ3 | Can the proposed changes improve small-vehicle detection while keeping inference costs low? | 5.6 |
| RQ4 | How does performance differ between seen and held-out camera views on SoICT? | 5.4.2 |

Với RQ3, hãy xác định trước mức tăng độ trễ hoặc bộ nhớ mà nhóm có thể chấp nhận. Với RQ4, chênh lệch AP còn phụ thuộc vào cảnh và thành phần tập test. Phép so sánh hiện tại chưa tách riêng được ảnh hưởng của các frame gần nhau.

### 3.3. Kiểm tra lại nguồn và định nghĩa kỹ thuật

| Vị trí | Vấn đề | Cách sửa |
|---|---|---|
| [YOLO26 ở mục 2.1](main.tex#L245) | [Bài báo, mục 3.2.1](https://arxiv.org/html/2606.03748v1#S3.SS2.SSS1) gọi one-to-one là mặc định. [Tài liệu Ultralytics](https://docs.ultralytics.com/models/yolo26/) ghi one-to-many là mặc định khi dự đoán và đánh giá. | Mô tả ngắn hai chế độ và ghi rõ nhóm dùng one-to-one khi suy luận, không chạy NMS. Có thể bỏ nhận định về mặc định của thư viện. |
| [Bảng 1](main.tex#L273) | Cột xử lý đa tỉ lệ của YOLO26 chỉ ghi STAL. Đây là cơ chế gán nhãn cho mục tiêu nhỏ. | Ghi ba mức đặc trưng có stride 8, 16 và 32 như [mục 4.2.4](main.tex#L679). Giải thích STAL ở đoạn gán nhãn. |
| [SAHI ở mục 2.2](main.tex#L300) | Báo cáo gộp ba mức tăng AP cho VisDrone và xView. [Bảng 1 và 2 của SAHI](https://arxiv.org/pdf/2202.06934#page=3) dùng AP50 và các cấu hình khác nhau. | Nêu rõ dataset, metric và cặp cấu hình. Với FCOS trên VisDrone, bảng ghi 25,8 khi chạy toàn ảnh và 31,0 khi kết hợp toàn ảnh với các lát chồng lấn. Chênh lệch là 5,2 điểm AP50. Con số 6,8 trong phần diễn giải của bài gốc không khớp với cặp này. |
| [Mục 3.3](main.tex#L403) và [4.5](main.tex#L866) | [UA-DETRAC, mục 2.1](https://www.albany.edu/faculty/mchang2/files/2020_01_CVIU_DETRAC.pdf#page=4) ghi che khuất một phần từ 1% đến 50%. Báo cáo mô tả evaluator dùng khoảng (0%, 50%]. | Xác minh quy tắc thực tế của evaluator và giải thích cách xử lý trường hợp trên 0% nhưng dưới 1%. |
| [Tài liệu tham khảo](references.bib#L89) | Mục Mathur và cộng sự mới có họ tác giả, tên hội nghị viết tắt. Một số bài khác dùng thông tin arXiv sơ bộ. | Đối chiếu tên tác giả, tên hội nghị, năm và DOI với bản xuất bản chính thức nếu có. |

### 3.4. Giải thích ứng dụng đếm xe và điều khiển đèn

Tiêu đề đặt cả detection, counting và adaptive signal control ở vị trí nổi bật. [Mục 3.4](main.tex#L463) giải thích khái niệm, còn [phần thảo luận](main.tex#L1261) mới nói ngắn về cách demo dùng số xe trung bình. Nên bổ sung khoảng một trang trong Methodology về luồng xử lý của demo.

1. Nêu cách xác định hướng vào giao lộ và vùng ảnh dùng để đếm.
2. Ghi ngưỡng confidence dùng trong demo, số frame lấy mẫu và khoảng thời gian quan sát.
3. Giải thích cách tính số xe trung bình cho từng hướng và cách hệ thống dùng giá trị đó để chia thời gian đèn xanh.
4. Minh họa một chu kỳ bằng sơ đồ hoặc ví dụ lấy từ demo thực tế. Ghi rõ quy tắc khi một hướng không có xe nếu hệ thống có xử lý trường hợp này.
5. Nêu giới hạn của phép đo. Một xe dừng tại chỗ có thể xuất hiện trong nhiều frame. Số xe trung bình trong ảnh vì thế không cho biết có bao nhiêu xe riêng biệt đã đi qua giao lộ.

Chỉ mô tả các chức năng đã xác minh. Để kết luận hệ thống giúp giảm thời gian chờ, nhóm cần so sánh với chu kỳ cố định trong cùng điều kiện giao thông.

## 4. Cách tăng giá trị nghiên cứu

### 4.1. Làm rõ điều kiện so sánh

[Mục 5.1](main.tex#L909) trình bày các giá trị tham khảo của notebook. Người đọc cần biết giá trị nào thực sự được dùng cho từng checkpoint.

| Thiết lập tham khảo | Faster R-CNN | FCOS | DETR | YOLO26m |
|---|---|---|---|---|
| Khởi tạo backbone | ImageNet V1 | ImageNet V1 | ImageNet V1 | COCO |
| Optimiser | SGD | SGD | AdamW | MuSGD |
| Ngưỡng lọc trước khi tính AP | 0,05 | 0,05 | 0,05 | 0,001 |

- Ghi cấu hình thực tế theo mô hình và dataset, gồm nguồn trọng số, batch size, stride, số bước tối ưu, seed và quy tắc chọn checkpoint. Ví dụ, preset FCOS độc lập và notebook có cách khởi tạo khác nhau.
- Trên validation, kiểm tra mức thay đổi AP khi hạ ngưỡng lọc. Giữ giới hạn 100 dự đoán mỗi ảnh và cố định các điều kiện khác. Đặt quy tắc trước khi đánh giá test.
- Khi giải thích chênh lệch AP, xét cả dữ liệu tiền huấn luyện và ngân sách train. Với tốc độ, nêu rõ mục tiêu 25 FPS áp dụng cho detector trên GPU được đo. Thời gian đọc ảnh, truyền dữ liệu và đếm xe nằm ngoài phép đo này.

### 4.2. Phân tích kết hợp kích thước và che khuất

[Mục 5.3](main.tex#L1014) đang tách riêng hai yếu tố. Một biểu đồ nhiệt 3 × 3 trên UA-DETRAC có thể giúp trả lời câu hỏi sau.

> Among vehicles of the same size, how does detection performance change as occlusion increases?

Dùng ba hàng cho xe nhỏ, vừa và lớn theo ngưỡng COCO. Dùng ba cột cho xe không bị che, bị che một phần và bị che nặng. Mỗi ô nên có số hộp ground truth và recall tại ngưỡng đã chọn trên validation. Nếu có đủ mẫu, thêm AP để so sánh các detector trong cùng một ô.

Các nhóm che khuất dùng chung một phần dự đoán sai, nên cần thận trọng khi so sánh AP giữa các nhóm. Nếu đã lưu dự đoán theo frame và nhãn che khuất tương ứng, nhóm có thể thực hiện phân tích này mà không cần train lại.

### 4.3. Bổ sung nghiên cứu về camera giao thông cố định

[Mục 2.2](main.tex#L288) đã giải thích các ý tưởng từ ảnh trên không và cảnh đông người. Để liên hệ chặt hơn với đề tài, có thể chọn thêm 4–6 nghiên cứu dùng camera giao thông cố định. Với từng bài, ghi detector, dataset và cách chia tập, cách đánh giá xe nhỏ hoặc che khuất, phần cứng và cách đo tốc độ.

Sau bảng, giải thích những khác biệt nào khiến kết quả khó so sánh và cách benchmark của nhóm xử lý từng điểm. Tránh xếp hạng các số liệu thu được trong điều kiện khác nhau.

Ở [đoạn tổng hợp survey](main.tex#L337), hãy đọc các phần liên quan của từng bài trước khi viết lại nhận định. Ghi ngắn gọn nguồn tìm kiếm, từ khóa, thời gian tìm và tiêu chí chọn bài. Giữ cách gọi khảo sát có cấu trúc nếu nhóm chưa thực hiện quy trình systematic review.

## 5. Kiểm tra hình thức trước khi nộp

- [ ] Xác nhận danh sách tác giả. [Lệnh `\author`](main.tex#L38) có sáu tên, còn [trang bìa](main.tex#L75) hiển thị năm tên. Kiểm tra cả ngày trong `\date`.
- [ ] Chủ động ngắt dòng tiêu đề để từ “Signal” không bị tách thành “Sig-nal”.
- [ ] Đổi màu trích dẫn xanh lá sáng sang xanh navy hoặc đen để dễ đọc khi in.
- [ ] Rút gọn phần giới thiệu các detector bị lặp giữa Introduction và Related Work.
- [ ] Chia đoạn dài theo từng ý và thống nhất cỡ chữ, cách ghi chú thích trong các hình kiến trúc.
- [ ] Nếu mẫu nộp cho phép và nhóm muốn thêm phần tóm tắt, cân nhắc Abstract khoảng 150–200 từ.

## 6. Đánh giá tổng quan

Điểm dưới đây là nhận xét chủ quan về bản thảo, chưa tính kết quả thực nghiệm và không đại diện cho thang chấm của giảng viên.

| Phần | Điểm trên 10 | Nhận xét |
|---|---|---|
| Introduction | 7,5 | Động lực rõ, phần đóng góp còn ngắn. |
| Related Work | 7 | Bao quát nhiều hướng, cần thêm nghiên cứu trực tiếp về giao thông. |
| Background | 8,5 | Định nghĩa và công thức dễ theo dõi. |
| Methodology | 8,5 | Mô tả detector chi tiết, cần giải thích thêm demo. |
| Experimental Design | 8 | Có đối chứng và phân tích cách chia tập, cần làm rõ cấu hình thực tế. |
| Academic Writing | 7 | Một số đoạn vẫn giống hướng dẫn chạy thí nghiệm. |
| Presentation | 7,5 | Bố cục hợp lý, còn một số chi tiết ở bìa và hình minh họa. |

# Đối chiếu kế hoạch đồ án Xử lý ảnh số — Nhóm 20

Phạm vi là phân loại ảnh **một biển báo đã cắt** vào 43 lớp GTSRB. Kế hoạch giữ hai nhánh HOG–SVM và CNN. Mốc kiểm tra là commit `50e05d3` trước khi cập nhật tài liệu. Repo có EDA, bảng nhãn, thống kê các tập và 43 ảnh minh họa. Các script huấn luyện, đánh giá, tiền xử lý và demo vẫn có phần chưa cài đặt. Chưa có các file pickle và trọng số trong checkout để chạy kiểm chứng đầu cuối.

Nguồn đối chiếu gồm [PDF yêu cầu đồ án](YeuCau_DoAn_XuLyAnh.pdf), phiếu chấm `Phieu_diem_Xu_ly_anh_cuoi_ky.xlsx` do nhóm cung cấp, [bộ slide](Slide-20261107T060104Z-1-001/), [EDA](results/eda/input_analysis.md) và [phân công](worklog.md). Số trang dẫn dưới đây tính theo trang PDF, bắt đầu từ 1. Phiếu chấm được đọc ở sheet **Cuối kỳ** và **Hướng dẫn**.

## 1. Đối chiếu đủ 15 tiêu chí chấm

| Mục | Điểm thang · SV | Hiện trạng repo | Minh chứng cần hoàn thiện và lý do |
| --- | --- | --- | --- |
| 1.1 | 20 · A | Có EDA và sơ đồ nháp, hoàn thiện lại luồng màu | Cập nhật sơ đồ xuất từ EDA theo README mới, ghi rõ ảnh đầu vào là vùng biển báo, kích thước gốc/32×32, RGB, điều kiện ảnh và nhãn đầu ra. HSV cần dùng nhánh còn màu. |
| 1.2 | 20 · A | Khung lớp tiền xử lý và augmentation | Chạy resize, chuyển xám, chuẩn hóa và các biến thể lọc/cân bằng histogram. Xuất ảnh cùng mẫu trước/sau, histogram và tham số. Nếu tăng cường dữ liệu, chỉ dùng trên Train và giữ nghĩa biển báo. |
| 1.3 | 30 · B | Khung CNN và vòng huấn luyện | Huấn luyện và nạp lại checkpoint, mô tả tensor `[N,C,32,32]`, 43 logits, cấu hình và lý do chọn CNN. PDF trang 2 yêu cầu split, biểu đồ Loss/Accuracy và bốn siêu tham số huấn luyện. |
| 1.4 | 20 · A | Kế hoạch so sánh nhiều phiên bản dữ liệu | Chọn cùng một CNN và ảnh xám cho mốc gốc, cân bằng histogram toàn cục và CLAHE. Giữ cùng split, chuẩn hóa, seed và lịch huấn luyện để đo riêng tác động của xử lý histogram. Báo kết quả thực tế kể cả khi cải tiến giảm điểm. |
| 1.5 | 20 · B | Khung app, predictor và video processor | Chạy demo nạp ảnh JPG/PNG, hiển thị ảnh gốc, ảnh trung gian, nhãn và score. Đây là luồng đầu vào được PDF trang 2–3 chấp nhận. Video/camera phụ thuộc nhu cầu mở rộng. |
| 2.1 | 20 · A | Có EDA, phân bố lớp, 43 ảnh, ghi nhận 34.799/4.410/12.630 mẫu | Ghi link đúng bản Kaggle và cách lấy ba file, xác nhận ảnh–nhãn và tập chia khi tải lại. Ghi rõ ảnh gốc PPM, dữ liệu đóng gói pickle và ví dụ PNG có trong repo. |
| 2.2 | 25 · B | Có khung tính độ đo | Báo Accuracy, Precision, Recall, F1 theo lớp và macro trên Test, kèm số mẫu mỗi lớp. Đo thời gian nếu đưa ra nhận xét hiệu năng, ghi môi trường và phạm vi phép đo. |
| 2.3 | 20 · B | Có khung phân tích nhầm lẫn | Xuất ma trận 43×43 và ảnh đúng/sai theo thứ tự gốc → xử lý → dự đoán. Phân tích các cặp hay nhầm, ví dụ chữ số tương tự hoặc ảnh mờ, cùng giới hạn dữ liệu. |
| 2.4 | 20 · B | Có khung HOG, HSV và SVM | Chạy HOG–SVM làm mốc, thêm HOG + HSV–SVM để đo đóng góp màu, so với CNN trên cùng tập Test. Bảng mô hình và bảng tiền xử lý là hai bảng theo PDF trang 3. |
| 2.5 | 25 · A | Có khung tạo biến dạng và đánh giá | Chọn vài điều kiện có mức xác định như giảm sáng, thêm nhiễu, làm mờ. So với ảnh sạch, dùng cùng ảnh và nhãn. Nếu ablation mô hình, huấn luyện lại biến thể bỏ thành phần khi phép thay đổi làm khác đầu vào lúc huấn luyện. |
| 3.1 | 25 · B | Worklog đã liệt kê 8 phần, chưa có bản Word hoàn chỉnh | Ghép đủ 8 phần theo PDF và thêm pseudo-code hoặc mô tả thuật toán. Phiếu hướng dẫn chấm nhóm 3 dựa trên báo cáo Word và vẫn có vấn đáp theo người phụ trách. |
| 3.2 | 20 · A | EDA là phần khảo sát ban đầu | Trình bày từ khảo sát dữ liệu đến lựa chọn kỹ thuật, thực nghiệm và đánh giá. Mỗi kết luận về hiệu quả cần trỏ tới số liệu hoặc ảnh đã chạy. |
| 3.3 | 25 · B | Có ảnh và hình EDA | Bổ sung hình tiền xử lý, HOG, đường học, các ca dự đoán và bảng so sánh. Đánh số, chú thích và dẫn hình/bảng trong nội dung. |
| 3.4 | 20 · A | Có kế hoạch IEEE | Dùng IEEE và trích dẫn trong nội dung cho dataset, thuật toán, slide và hình mượn. Phiếu cho IEEE hoặc APA, PDF trang 2 nêu IEEE. |
| 3.5 | 20 · A | Có checklist, chưa có bản nộp hoàn chỉnh | Kiểm tra tối thiểu 40 trang chưa tính phụ lục, lề/định dạng theo mẫu trường và nguồn trích dẫn. Mốc trang lấy từ PDF trang 2. |

## 2. Đối chiếu tám bộ slide với thuật toán

| Tài liệu | Phần áp dụng | Mức độ bám bài |
| --- | --- | --- |
| Lecture 01 — Giới thiệu | Phân tích đầu vào, đường đi của ảnh, đầu ra phân loại | Dùng để giải thích bài toán và thiết kế hệ thống. |
| Lecture 02 — Ảnh số cơ bản | Kích thước, kênh ảnh, lượng tử hóa 8-bit, lấy mẫu và resize | Áp dụng trực tiếp cho mô tả dữ liệu đầu vào. |
| Giới thiệu OpenCV, tr. 14–21 | RGB/BGR và ảnh xám, Gaussian/Median, Canny minh họa, cắt/resize | Bám trực tiếp. Chốt RGB tại biên hệ thống và đổi BGR sang RGB nếu đọc bằng OpenCV. |
| Lecture 03 — Biến đổi cường độ và lọc không gian, tr. 25–28, 41–62, 73–75 | Gamma, cân bằng histogram toàn cục và xử lý histogram cục bộ | Cân bằng toàn cục và gamma bám trực tiếp. CLAHE là ứng dụng mở rộng của xử lý histogram cục bộ. Script archive dùng `clipLimit=2.0`, `tileGridSize=(4,4)`. Đây là cấu hình tham chiếu của code, không phải giá trị slide quy định. |
| Lecture 04 — Lọc miền tần số, tr. 69–71 | Homomorphic filtering và liên hệ với ảnh tối | Có trong slide. Chỉ thử nếu còn thời gian sau khi hoàn tất hai bảng đánh giá chính. |
| Hình thái tuần 5, tr. 18, 20 và phần phép mở/đóng | Co, giãn, Opening/Closing để làm sạch mask | Bám trực tiếp nếu làm thêm tìm vùng biển báo. Kiến thức trùng với bài tập tuần 5. |
| Phân vùng ảnh, tr. 11, 18–21, 34 | Sobel/Canny để minh họa biên, Otsu/IsoData để thử phân ngưỡng | Bám trực tiếp. Có thể dùng cho minh họa hoặc tìm vùng mở rộng. Otsu phân ngưỡng cường độ, còn ngưỡng HSV chọn theo dải màu. Bài tập tuần 6 có IsoData. |
| Chương 6 — Trích đặc điểm, tr. 8–9 | HOG đo phân bố hướng gradient theo cell/block | Bám trực tiếp. Slide minh họa cell 8×8, khung code đặt 4×4 cho ảnh 32×32. Có thể so sánh hai cấu hình trên Validation, giữ nguyên các tham số còn lại. |

HSV Histogram kết hợp kiến thức không gian màu và histogram. SVM và Random Forest là mô hình phân loại bổ sung. CNN được nêu trực tiếp trong PDF yêu cầu trang 1. Hu, PCA, LDA, LBPH, SIFT và SURF xuất hiện trong slide Chương 6, có thể dùng làm hướng mở rộng khi cần.

## 3. Những chỗ đã sửa trong kế hoạch và lý do

| Thay đổi | Lý do và căn cứ |
| --- | --- |
| Tách hai nhánh HOG và HSV ngay sau ảnh màu đã resize. Thống nhất đầu vào RGB và cấu hình tiền xử lý CNN giữa train và demo. | Grayscale làm mất sắc độ. Dùng ảnh chuyển xám để tạo HSV sẽ làm mất lợi ích của đặc trưng màu. Cùng cấu hình train và suy luận giúp demo nhận đúng kiểu và dải giá trị đầu vào của mô hình. |
| Dùng ba biến thể ảnh xám với cùng `CNNBaseline`. Giữ `data0–data8` trong phần tham chiếu. | Các biến thể có sẵn thay đổi cả màu, cân bằng histogram và chuẩn hóa, nên chênh lệch kết quả giữa chúng chưa cho biết riêng thuật toán nào đóng góp. PDF trang 3 yêu cầu so sánh tiền xử lý. |
| Chốt HOG–SVM làm baseline, HOG + HSV–SVM để kiểm tra đóng góp của màu, CNN làm mô hình chính. | HOG bám Chương 6. Hai mốc dùng cùng SVM cho phép so tác động của việc thêm histogram màu. Random Forest là lựa chọn mở rộng. |
| Dùng Validation để chọn cách xử lý, tham số, checkpoint. Đánh giá Test sau khi chốt. | Dùng Test để chọn phương án làm mất vai trò đánh giá độc lập. Mean/std hoặc bộ chuẩn hóa đặc trưng nếu dùng chỉ fit trên Train. Xoay/dịch/đổi sáng chỉ áp dụng cho Train, theo mức vẫn giữ nhãn. |
| Ghi 95% là mục tiêu nội bộ. Ưu tiên demo nạp ảnh và chuyển video/camera, FPS, Top-3 sang tùy chọn. | PDF không đặt ngưỡng Accuracy và cho phép tải ảnh từ máy. Với bộ ảnh biển báo đã cắt, dự đoán một nhãn và hiển thị ảnh trung gian đáp ứng phạm vi phân loại. Tìm hộp bao trên ảnh đường phố là bài toán mở rộng. |
| Sửa phần ghi nguồn và tiến độ dataset, bám lý thuyết theo kỹ thuật thực dùng, làm rõ Word và video vấn đáp riêng. | Bản checkout chỉ có script, bảng nhãn và ảnh EDA. PDF yêu cầu báo cáo đủ 8 phần, ảnh minh họa và IEEE. Sheet Hướng dẫn yêu cầu video riêng theo người được giao. |

Phạm vi chỉnh là `README.md`, `worklog.md` và `RANG_BUOC_DU_AN.md`. Việc cập nhật hình EDA đã xuất và code triển khai được ghi vào việc cần hoàn thiện theo tiêu chí liên quan.

## 4. Phân công và kiểm tra công thức phiếu điểm

| Thành viên | Mục 1 thang | Mục 2 thang | Mục 3 thang | Tổng thang | Số nội dung | Tối đa theo hướng dẫn |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 60 | 45 | 60 | 165 | 8 | 100 |
| B | 50 | 65 | 50 | 165 | 7 | 100 |

Cả 15 nội dung đã có đúng một người phụ trách trong worklog. Tối đa lý thuyết tính theo `MIN(100, MIN(M1,40)+MIN(M2,40)+MIN(M3,40))`. Đây là mức tối đa nếu đạt đủ điểm được giao. Tổng thang 330 và ba tổng nhóm 110 đều khớp các dòng điểm trong phiếu.

| Vị trí sheet Cuối kỳ | Lỗi trong mẫu | Đề xuất cho bản điền của nhóm |
| --- | --- | --- |
| E35:E38 | Cột Mục 3 đang cộng C và D của cùng hàng. | Tính điểm các dòng 26–30 theo sinh viên và chặn 40. |
| F35:F38 | Cột Tổng kết đang đếm số nội dung phụ trách. | Cộng C:E của cùng hàng và chặn 100. Có thể giữ công thức đếm ở cột riêng nếu nhóm cần. |
| Định dạng có điều kiện | Quy tắc tô đỏ dưới 80 đang áp vào E35:E38. | Chuyển quy tắc sang F35:F38, tham chiếu tổng từng hàng. |
| F12 và các dòng chi tiết | Sheet Hướng dẫn yêu cầu dán link video, nhưng F12 trống và bảng chính chỉ hiện đến Chữ ký ở E12. | Bổ sung tiêu đề Link video vấn đáp ở F12 trên bản điền hoặc dùng đúng cột do giảng viên cung cấp. |

Công thức đề xuất tại dòng 35 để sao chép xuống dòng 38.

    E35 =IF($B35="","",MIN(SUMIF($D$26:$D$30,$B35,$C$26:$C$30),40))
    F35 =IF($B35="","",MIN(SUM(C35:E35),100))

Quy tắc tô đỏ áp dụng cho F35:F38.

    =AND(ISNUMBER(F35),F35<80)

Các công thức được đối chiếu với địa chỉ ô và tính lại theo phân công trong worklog. Phiếu gốc được dùng làm nguồn đọc. Chưa có tên và MSSV đầy đủ để điền phiếu của nhóm.

## 5. Thứ tự triển khai

1. A chuẩn bị ba file dữ liệu đúng nguồn, chốt hợp đồng RGB/xám và xuất một bộ ảnh trung gian.
2. B chạy HOG–SVM và CNN trên dữ liệu đó. A so sánh ba biến thể tiền xử lý trên Validation. B có thể triển khai sớm luồng demo nạp ảnh với cấu hình mô hình đang có.
3. Chốt biến thể và checkpoint, đánh giá Test, xuất hai bảng so sánh, ma trận nhầm lẫn, ảnh đúng/sai và một thí nghiệm độ bền.
4. Nghiệm thu demo với checkpoint đã lưu. Tổng hợp Word, hình minh họa, trích dẫn IEEE và video vấn đáp theo 15 nội dung đã giao.

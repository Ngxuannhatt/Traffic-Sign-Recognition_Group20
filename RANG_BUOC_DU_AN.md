# RÀNG BUỘC TỔNG DỰ ÁN: NHẬN DẠNG TÍN HIỆU GIAO THÔNG (GTSRB)

> **Tài liệu bắt buộc đọc cho mọi thành viên trước khi code, chạy thực nghiệm hoặc viết báo cáo.**  
> Tổng hợp từ:
> 1. `YeuCau_DoAn_XuLyAnh.pdf` (Yêu cầu bắt buộc của giảng viên)
> 2. `Phieu_diem_Xu_ly_anh_cuoi_ky.xlsx` (Tiêu chí chấm điểm 15 mục `1.1`–`3.5`, tổng 330đ)
> 3. Thư mục `Slide-20261107T060104Z-1-001/` (8 file slide bài giảng của **ThS. Phù Khắc Anh, FIT, HCMUTE**)

---

## 1. NHỮNG GÌ DỰ ÁN **BẮT BUỘC PHẢI LÀM** (MUST DO)

### 1.1. Ràng buộc về Bộ dữ liệu (Yêu cầu 1 — `YeuCau_DoAn_XuLyAnh.pdf`)
- [ ] **Nguồn gốc & quy trình rõ ràng:** Nêu rõ bộ dữ liệu **GTSRB** tải từ **Kaggle** (kèm công cụ và quy trình thu thập/đóng gói từ `archive/datasets_preparing.py`).
- [ ] **Mô tả đầy đủ thông tin dataset:**
  - Kích thước ảnh (`32×32` sau chuẩn hóa; thống kê cả kích thước gốc `sizes` trên `train`, `valid`, `test`).
  - **Định dạng ảnh:** Nêu rõ ảnh gốc GTSRB là `.ppm`, bản Kaggle đóng gói trong `.pickle` (`uint8`, `32×32×3`), và **xuất ảnh minh họa thật định dạng `.png`** để làm minh chứng trực quan.
  - **Số lớp & ý nghĩa của TỪNG lớp:** Bảng đầy đủ **43 lớp (`0`–`42`)** có cả tên tiếng Anh, ý nghĩa tiếng Việt và nhóm biển báo.
  - **Tỷ lệ chia Train – Validation – Test:** Chính xác số mẫu và `%` (`34,799 / 4,410 / 12,630`, tương ứng `67.13% / 8.51% / 24.36%`, tổng `51,839`).
  - **Minh chứng hình ảnh:** Phải có hình ảnh mẫu thật từ dataset (ảnh đại diện + lưới 43 lớp).
- [ ] **Tiền xử lý cơ bản:** Resize, Normalize, Augmentation (phải giải thích lý do **chỉ** chọn phép biến đổi bảo toàn nhãn).

### 1.2. Ràng buộc về Mô hình & Thuật toán Xử lý ảnh (Yêu cầu 2)
- [ ] Có **ít nhất 1 pipeline hoàn chỉnh** và **ít nhất 1 thuật toán/mô hình chính** (dự án có 2 nhánh song song: *Classical DIP + ML Baseline* và *Deep Learning CNN*).
- [ ] Bắt buộc mô tả rõ:
  - **Vì sao chọn mô hình/thuật toán đó?**
  - **Input – Output** cụ thể (shape, kiểu dữ liệu, dải giá trị).
  - **Sơ đồ pipeline xử lý ảnh** rõ ràng.
- [ ] Vì dự án dùng **Deep Learning (CNN)** nên bắt buộc phải có:
  - Phân chia `Train / Validation / Test` rõ ràng.
  - **Biểu đồ Loss và Accuracy** theo từng epoch (Learning Curve).
  - Ghi đầy đủ siêu tham số: **Epoch, Batch size, Optimizer, Learning rate** (cùng Dropout, callbacks).
- [ ] **Bám sát kiến thức slide bài giảng:** Ưu tiên cài đặt, giải thích công thức toán và sử dụng đúng các hàm OpenCV mà giảng viên đã dạy (xem Bảng mục 3 bên dưới).

### 1.3. Ràng buộc về Báo cáo Khoa học (Yêu cầu 3)
- [ ] **Độ dài tối thiểu:** **≥ 40 trang (KHÔNG tính phụ lục)**.
- [ ] **Đúng cấu trúc bắt buộc 8 phần:**
  1. Giới thiệu đề tài
  2. Tổng quan lý thuyết xử lý ảnh *(bám sát 8 file slide bài giảng)*
  3. Mô tả bài toán & dataset *(đủ 43 lớp + ảnh minh họa)*
  4. Phương pháp đề xuất / mô hình
  5. Thí nghiệm – kết quả – so sánh
  6. Demo ứng dụng
  7. Kết luận & hướng phát triển
  8. **Tài liệu tham khảo đúng chuẩn IEEE** *(bắt buộc IEEE — phải có trích dẫn `[1]`, `[2]`... trong nội dung)*
- [ ] **Có hình minh họa quá trình xử lý** (ảnh gốc → từng bước trung gian → kết quả cuối).
- [ ] **Có pseudo-code hoặc mô tả thuật toán** cho các bước/mô hình chính (không chỉ mô tả suông hoặc dán code thô).
- [ ] Toàn bộ hình ảnh, sơ đồ, bảng biểu rõ nét, có **đánh số và chú thích đầy đủ**.

### 1.4. Ràng buộc về Ứng dụng Demo (Yêu cầu 4 & Phiếu điểm Mục 1.5)
- [ ] **Chạy trực tiếp được khi bảo vệ** bằng 1 câu lệnh (dự án dùng **Streamlit** — `streamlit run app/app.py`).
- [ ] **Đầu vào:** Hỗ trợ chọn **ảnh từ máy**, **video**, hoặc **camera (webcam)**.
- [ ] **Xử lý:** Chạy **toàn bộ pipeline** đã xây dựng (không bỏ bước tiền xử lý).
- [ ] **Đầu ra:** Hiển thị ảnh kết quả, **label dự đoán + score (Top-3 xác suất)**, **tốc độ (ms/FPS)** và **các ảnh trung gian của từng bước xử lý**.

### 1.5. Ràng buộc về Đánh giá Kết quả (Yêu cầu 5 & Phiếu điểm Mục 2.2–2.5)
- [ ] Bắt buộc đủ chỉ số phân loại: **`Accuracy`**, **`Precision`**, **`Recall`**, **`F1-score`** + **tốc độ (`ms/ảnh`, `FPS`)**.
- [ ] Bắt buộc có **2 bảng so sánh**:
  1. **So sánh giữa các mô hình** (vd: `HOG + SVM` / `RF` vs `CNNBaseline` vs `TrafficSignCNN`).
  2. **So sánh giữa các kỹ thuật preprocessing** (vd: `data0` vs `data3` vs `data6` vs `data8`, hoặc `Global HistEq` vs `CLAHE` vs `Gamma` / `Homomorphic`).
- [ ] Minh họa kết quả bằng hình ảnh: **Ảnh gốc đầu vào → Ảnh sau xử lý → Ảnh dự đoán của mô hình** (cả trường hợp **đúng** và **sai**).
- [ ] Phân tích sâu: **Vì sao mô hình tốt/xấu**, **lỗi thường gặp** (Confusion Matrix `43×43`), **điều kiện hạn chế của dataset**, **hướng cải thiện**.
- [ ] Đánh giá **độ bền vững (robustness)** dưới điều kiện khác (ánh sáng, nhiễu, mờ, góc chụp, độ phân giải), bộ ảnh thực tế ngoài GTSRB và thí nghiệm **ablation**.

### 1.6. Ràng buộc về Tổ chức Nhóm & Mã nguồn
- [ ] Theo `Phieu_diem_Xu_ly_anh_cuoi_ky.xlsx`, mỗi mục **`1.1`–`3.5`** chỉ giao cho **đúng 1 sinh viên** chịu trách nhiệm thực hiện & trình bày vấn đáp (cân bằng **165đ / 165đ**, cả 3 mục lớn mỗi người ≥ 45đ thang để tối ưu trần 40đ/mục).
- [ ] Giữ nguyên kiến trúc **mỗi lớp (class) 1 module riêng** trong `src/`, `app/`, `configs/`.

---

## 2. NHỮNG GÌ DỰ ÁN **KHÔNG ĐƯỢC LÀM** (MUST NOT DO)

| # | Điều cấm | Lý do / Hậu quả |
| :---: | :--- | :--- |
| 1 | ❌ **Không có dataset hoặc thiếu minh chứng hình ảnh dataset** | `YeuCau_DoAn_XuLyAnh.pdf` quy định rõ: *"Không có dataset → đồ án không hợp lệ"*. |
| 2 | ❌ **Báo cáo dưới 40 trang** (không tính phụ lục) hoặc thiếu/sai thứ tự 8 phần | Vi phạm yêu cầu hình thức bắt buộc của báo cáo khoa học. |
| 3 | ❌ **Copy nội dung/hình ảnh từ mạng hoặc tài liệu không trích dẫn chuẩn IEEE** | Vi phạm tính học thuật; phải dùng trích dẫn `[1]`, `[2]` chuẩn **IEEE** (không dùng APA thay thế). |
| 4 | ❌ **Lật ngang hoặc lật dọc ảnh (Flip) khi Data Augmentation** | Làm **sai nghĩa nhãn** biển báo có hướng (vd: `Turn left ahead` ↔ `Turn right ahead`, `Keep left` ↔ `Keep right`, `Dangerous curve left` ↔ `right`). |
| 5 | ❌ **Rò rỉ dữ liệu (Data Leakage)** | Tuyệt đối KHÔNG áp dụng Data Augmentation, oversampling, hay tính `mean`/`std` trên tập **Validation / Test**. |
| 6 | ❌ **Gộp 2 thành viên vào cùng 1 mục vấn đáp trên phiếu điểm** | Trái quy định Sheet `Hướng dẫn` (`mỗi nội dung chỉ đúng 1 sinh viên`). |
| 7 | ❌ **Gộp nhiều class/module khác trách nhiệm vào chung 1 file Python** | Phá vỡ cấu trúc chuẩn của dự án, gây xung đột khi 2 người làm song song. |
| 8 | ❌ **Dùng số liệu giả, kết quả chưa chạy thật hoặc ảnh minh họa cắt ghép** | Toàn bộ bảng biểu, CSV, biểu đồ, ảnh phải sinh trực tiếp từ code và tái lập được. |
| 9 | ❌ **Chỉ gọi thư viện hộp đen mà không có pseudo-code/công thức & giải thích tham số** | Trái yêu cầu báo cáo & vấn đáp môn Xử lý ảnh số. |
| 10 | ❌ **Đẩy file dữ liệu nặng (`archive/*.pickle`, `archive.zip`) hoặc model weights nặng lên Git** | Đã chặn trong `.gitignore`; chia sẻ qua Drive/LFS nếu cần. |
| 11 | ❌ **Báo xong một nhiệm vụ khi chưa chạy test nghiệm thu** | Mọi task chỉ đánh `[x]` khi toàn bộ checklist và script kiểm thử chạy pass. |

---

## 3. BẢN ĐỒ KIẾN THỨC 8 SLIDE BÀI GIẢNG ↔ DỰ ÁN

| File Slide bài giảng | Kiến thức / Thuật toán / Hàm OpenCV đã dạy | Áp dụng vào Dự án (Module / Task) |
| :--- | :--- | :--- |
| **`xu-ly-anh_lecture01-introduction_buoi1.pdf`** | Định nghĩa ảnh số $f(x,y)$, pixel, loại ảnh (Grayscale 1ch, RGB 3ch, RGBA 4ch); chuỗi Low-level → Mid-level → High-level vision; 10 bước xử lý ảnh cơ bản. | **A1.2** (`input_analysis.md`, `pipeline_overview.png`), **B7.1** (Chương 1 & 2 báo cáo). |
| **`xu-ly-anh_lecture02-digitalimagefundamentals_buoi2.pdf`** | Lấy mẫu & lượng tử hóa; độ phân giải không gian $M \times N$ & mức xám $L=2^k$ (8-bit: 256 mức); quan hệ lân cận $N_4, N_D, N_8$, tính liên thông 4/8, khoảng cách $D_e, D_4, D_8$. | **A1.2**, **A1.3** (`DatasetInspector`, mô tả ảnh `32×32`, `uint8`), **B7.1** (Chương 2 & 3). |
| **`gioi_thieu_opencv.pdf`** | Đọc/ghi ảnh (`cv2.imread`), chuyển màu (`cv2.cvtColor(BGR2GRAY)`), phân ngưỡng (`cv2.threshold`), **làm trơn lọc nhiễu** (`cv2.blur`, `cv2.GaussianBlur`, `cv2.medianBlur`), **tách biên** (`cv2.Canny`), cắt ảnh & `cv2.resize`. | **A2.1**, **A2.2** (`GrayscaleConverter`, `NoiseFilter`, `PreprocessingPipeline`), **B6.1** (Demo UI). |
| **`xu-ly-anh_lecture03-filteringinspatialdomain.pdf`** *(76 trang)* | Biến đổi cường độ: Negative (`cv2.subtract`), Log (`cv2.log` + `convertScaleAbs`), **Power-law / Gamma** (`cv2.pow`, vd $\gamma=0.5$ cho ảnh tối), **Contrast Stretching / LUT** (`cv2.LUT`).<br>Xử lý Histogram: `cv2.calcHist`, **Global Histogram Equalization** (`cv2.equalizeHist`), Histogram Specification, **Local Histogram Processing / CLAHE** (`cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8)).apply()`), **`cv2.normalize`** (MIN/MAX). | **A2.1**, **A2.2** (`ContrastEnhancer`, `ImageNormalizer`), **A3.1–A3.2** (so sánh `data0`–`data8` & Global vs Local/CLAHE), **A4.1** (tinh chỉnh `clipLimit`, `tileGridSize` cho ảnh `32×32`, thử Gamma cho ảnh tối), **A5.2** (ablation & ảnh thiếu sáng). |
| **`xu-ly-anh_lecture04-filteringinfrequencydomain_tuan03.pdf`** *(90 trang)* | Biến đổi Fourier 2D (DFT/FFT, FFT shift, zero-padding tránh wrap-around); lọc thông thấp **ILPF / BLPF / GLPF** (làm mịn); lọc thông cao **IHPF / BHPF / GHPF** & **Laplacian miền tần số** (làm nét); Unsharp masking / Highboost; **Homomorphic filtering** (tách chiếu sáng & phản xạ). | **A4.1** *(tùy chọn nâng cao/so sánh)*: thử nghiệm **GLPF/GHPF** hoặc **Homomorphic filtering** cho ảnh tối/ngược sáng; **A5.1** (tạo ảnh mờ/nhiễu) & **B7.1/A7.1** (Chương 2 lý thuyết lọc miền tần số). |
| **`xu-ly-anh_hinhthai_tuan05_buoi1.pdf`** *(83 trang)* | Lý thuyết tập hợp, phép toán logic nhị phân; phần tử cấu trúc (`cv2.getStructuringElement`); **Erosion** (`cv2.erode`), **Dilation** (`cv2.dilate`), **Opening** (`MORPH_OPEN` — khử nhiễu trắng), **Closing** (`MORPH_CLOSE` — lấp lỗ nhỏ), **`cv2.findContours`**, `cv2.floodFill`. | **B6.1** *(tùy chọn mở rộng)*: làm sạch mask màu HSV bằng Opening/Closing & tìm bounding box biển báo bằng `cv2.findContours` trên ảnh/video toàn cảnh; **A7.1/B7.1** (Chương 2 lý thuyết). |
| **`xu-ly-anh_phanvung_anh.pdf`** *(58 trang)* | Phân vùng theo biên: **Sobel** (`cv2.Sobel`), Prewitt, Roberts, **Laplacian** (`cv2.Laplacian`), **Canny** (`cv2.Canny`), **Morphological Gradient**.<br>Phân vùng theo ngưỡng: **Otsu** (`THRESH_BINARY + THRESH_OTSU`), **IsoData / Ridler-Calvard** (tự cài đặt), Background Symmetry, Triangle.<br>Phân vùng theo miền: K-means, Mean-Shift, Region Growing, Split & Merge. | **B2.1/B2.2** (minh họa biên Sobel/Canny), **B6.1** *(tùy chọn mở rộng)*: tách vùng biển báo trên ảnh thực tế/video bằng ngưỡng HSV + Morphology + Contours/Otsu; **A7.1/B7.1** (Chương 2 lý thuyết). |
| **`Chuong6_Trich_Dac_Diem.pdf`** *(10 trang)* | 4 yêu cầu trích đặc điểm (Discriminative, Invariance, Compactness, Efficiency).<br>**Hu Moments** ($\phi_1 \dots \phi_7$), **Haar-like + Integral Image**, **PCA / LDA / LBPH**, **SIFT** (DoG, 128 chiều), **SURF** (Hessian), **HOG** (cell `8×8`, gradient $G_x, G_y$, biên độ $m=\sqrt{G_x^2+G_y^2}$, hướng $\theta=\arctan(G_y/G_x)$, block histogram). | **B2.1, B2.2, B3.1, B3.2** *(nhánh Baseline truyền thống)*: trích đặc trưng **HOG** (bám sát 4 bước slide — lưu ý ảnh `32×32` có thể so sánh `cell=(4,4)` vs `(8,8)` đã dạy!) và có thể thử thêm **Hu Moments / LBPH / SIFT** hoặc **PCA** giảm chiều trước SVM; **A2.1/A4.1** (thử nghiệm đặc trưng kết hợp). |

---

## 4. CỔNG KIỂM TRA NHANH TRƯỚC KHI NỘP ĐỒ ÁN (PRE-SUBMISSION GATE)

- [ ] Đã có ảnh minh họa thật từ dataset (`.png`) + bảng đủ **43 lớp** kèm nghĩa tiếng Việt.
- [ ] Code không chứa phép lật ngang/dọc ảnh; không rò rỉ dữ liệu sang Valid/Test.
- [ ] Đã lưu đầy đủ biểu đồ Loss/Accuracy, Confusion Matrix `43×43`, `Accuracy/Precision/Recall/F1/FPS`, bảng so sánh **các mô hình**, bảng so sánh **các kỹ thuật preprocessing** và kiểm thử **robustness/ablation**.
- [ ] Demo `streamlit run app/app.py` chạy trực tiếp ổn định (ảnh + video + camera + ảnh trung gian + Top-3 score).
- [ ] Báo cáo đủ **≥ 40 trang** (chưa tính phụ lục), đúng **8 phần bắt buộc**, có **pseudo-code**, **hình ảnh minh họa có đánh số/chú thích**, và **TLTK chuẩn IEEE**.
- [ ] Cả 2 thành viên đã quay/chuẩn bị vấn đáp đúng **độc lập các mục của mình** (`A`: `1.1, 1.2, 1.4, 2.1, 2.5, 3.2, 3.4, 3.5`; `B`: `1.3, 1.5, 2.2, 2.3, 2.4, 3.1, 3.3`).

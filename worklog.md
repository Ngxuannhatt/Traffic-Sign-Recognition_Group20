# WORKLOG & KẾ HOẠCH DỰ ÁN: NHẬN DẠNG TÍN HIỆU GIAO THÔNG (TRAFFIC SIGN RECOGNITION)

> **Môn học:** Xử lý ảnh số (Digital Image Processing)  
> **Đề tài 27:** Phân loại các loại biển báo giao thông (Recognition / Classification) — Ứng dụng cho xe tự hành  
> **Dataset hiện có (`archive/`):** GTSRB (German Traffic Sign Recognition Benchmark) gồm **43 lớp** (`label_names.csv`), ảnh kích thước `32×32`, gồm `train.pickle`, `valid.pickle`, `test.pickle` và 9 bộ dữ liệu tiền xử lý sẵn (`data0.pickle` – `data8.pickle`) kèm `datasets_preparing.py`.  
> **Đối chiếu phiếu điểm:** `Phieu_diem_Xu_ly_anh_cuoi_ky.xlsx` (Tổng thang điểm: **330 điểm**, gồm **15 mục** từ `1.1` đến `3.5`).

---

## 1. PHÂN CÔNG CHÍNH THỨC THEO PHIẾU ĐIỂM (`Phieu_diem_Xu_ly_anh_cuoi_ky.xlsx`)

> **Quy tắc từ Sheet `Hướng dẫn`:**  
> - Mỗi nội dung (`1.1` … `3.5`) **chỉ giao cho đúng 1 sinh viên** thực hiện và trình bày vấn đáp.  
> - Điểm tối đa mỗi sinh viên ở mỗi mục là **40 điểm** và tổng tối đa **100 điểm/sinh viên**.  
> - Bảng dưới đây chia **đều tuyệt đối 165đ vs 165đ**, đảm bảo ở cả 3 mục (1, 2, 3) mỗi thành viên đều đạt **≥ 45đ thang** (vượt trần 40đ/mục).

| Mục | Nội dung theo Phiếu điểm | Thang điểm | SV phụ trách | Giai đoạn thực hiện trong Worklog |
| :---: | :--- | :---: | :---: | :--- |
| **1.1** | Phân tích bài toán, đặc điểm ảnh đầu vào & xây dựng sơ đồ pipeline tổng thể | 20 | **Thành viên A** | Phase 1 |
| **1.2** | Cài đặt các bước tiền xử lý & tăng cường ảnh (khử nhiễu, histogram/CLAHE, chuẩn hóa, augmentation) có minh họa trước/sau | 20 | **Thành viên A** | Phase 2 |
| **1.3** | Cài đặt kỹ thuật/mô hình xử lý ảnh chính của đề tài (CNN 43 lớp), giải thích nguyên lý & tham số quan trọng | 30 | **Thành viên B** | Phase 4 |
| **1.4** | Đề xuất & triển khai cải tiến so với phương pháp gốc (tối ưu tiền xử lý `data0`–`data8`, kết hợp đặc trưng HOG/HSV) | 20 | **Thành viên A** | Phase 3 & Phase 4 |
| **1.5** | Xây dựng giao diện/chương trình demo cho phép nạp ảnh, video hoặc camera, hiển thị kết quả & ảnh trung gian từng bước | 20 | **Thành viên B** | Phase 6 |
| **2.1** | Xây dựng bộ dữ liệu ảnh phù hợp: nguồn, số lượng, gán nhãn, chia train/valid/test, thống kê phân bố lớp | 20 | **Thành viên A** | Phase 1 & Phase 2 |
| **2.2** | Thực hiện thực nghiệm & thu thập kết quả bằng độ đo phù hợp (Accuracy, Precision/Recall/F1, tốc độ FPS/ms) | 25 | **Thành viên B** | Phase 5 |
| **2.3** | Phân tích kết quả định lượng & định tính: ma trận nhầm lẫn, ảnh minh họa đúng/sai, nguyên nhân thất bại | 20 | **Thành viên B** | Phase 5 |
| **2.4** | So sánh với phương pháp tham chiếu (baseline: HOG+SVM truyền thống, mô hình gốc chưa cải tiến) | 20 | **Thành viên B** | Phase 3 & Phase 5 |
| **2.5** | Đánh giá độ bền vững & mở rộng: ảnh điều kiện khác (ánh sáng, nhiễu, mờ, góc chụp), ảnh ngoài, thí nghiệm ablation | 25 | **Thành viên A** | Phase 5 & Phase 6 |
| **3.1** | Báo cáo đầy đủ các nội dung theo yêu cầu (Giới thiệu, Cơ sở lý thuyết, Phương pháp, Thực nghiệm, Kết luận, TLTK) | 25 | **Thành viên B** | Phase 7 |
| **3.2** | Nội dung báo cáo thể hiện rõ quá trình khảo sát, xây dựng và đánh giá giải pháp | 20 | **Thành viên A** | Phase 7 |
| **3.3** | Hình ảnh minh họa từng bước xử lý, sơ đồ, bảng biểu, thuật toán & kết quả rõ nét, đánh số và chú thích đầy đủ | 25 | **Thành viên B** | Phase 7 |
| **3.4** | Trích dẫn và tài liệu tham khảo đầy đủ, đúng quy cách (IEEE hoặc APA), có trích dẫn trong nội dung | 20 | **Thành viên A** | Phase 7 |
| **3.5** | Hình thức trình bày báo cáo đúng quy định và đảm bảo tính học thuật | 20 | **Thành viên A** | Phase 7 |

### Tổng kết cân bằng điểm & số mục giữa 2 thành viên

| Thành viên | Mục 1 (Trần 40đ) | Mục 2 (Trần 40đ) | Mục 3 (Trần 40đ) | Tổng thang điểm | Số mục phụ trách |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **Thành viên A** | `1.1 + 1.2 + 1.4` = **60đ** | `2.1 + 2.5` = **45đ** | `3.2 + 3.4 + 3.5` = **60đ** | **165 / 330 điểm** | **8 mục** |
| **Thành viên B** | `1.3 + 1.5` = **50đ** | `2.2 + 2.3 + 2.4` = **65đ** | `3.1 + 3.3` = **50đ** | **165 / 330 điểm** | **7 mục** |

> **Quy ước ký hiệu trong Worklog:**  
> - `[Phiếu điểm: Mục X.Y]` gắn ở đầu mỗi nhiệm vụ để biết chính xác nhiệm vụ đó phục vụ cho mục nào trong file Excel.  
> - `🔗 Phụ thuộc:` Ghi rõ nhiệm vụ nào của thành viên còn lại cần xong trước; nếu không ghi thì hai bạn làm **song song độc lập**.

---

## 2. KẾ HOẠCH CHI TIẾT TỪNG GIAI ĐOẠN (PHASES)

---

### PHASE 1: Khởi tạo môi trường, Phân tích bài toán & Xây dựng dữ liệu (EDA)
**Mục tiêu:** Cài đặt môi trường thống nhất, phân tích đặc điểm ảnh đầu vào, xây dựng sơ đồ pipeline tổng thể và thống kê bộ dữ liệu GTSRB 43 lớp.

#### Nhiệm vụ Thành viên A (3 nhiệm vụ)
- **A1.1** `[Mục 1.1]`: Tạo cấu trúc thư mục chuẩn (`src/`, `notebooks/`, `models/`, `results/`, `app/`) và file `requirements.txt` (`numpy`, `opencv-python`, `matplotlib`, `scikit-learn`, `scikit-image`, `tensorflow`/`pytorch`, `streamlit`, `tqdm`, `pandas`, `seaborn`).
- **A1.2** `[Mục 1.1]`: Phân tích bài toán & đặc điểm ảnh đầu vào (nguồn GTSRB, kích thước `32×32`, kênh màu RGB/Grayscale, điều kiện chụp thực tế ngoài trời) và **vẽ sơ đồ pipeline tổng thể** (`Ảnh đầu vào → Tiền xử lý → Trích đặc trưng / CNN → Kết quả nhận dạng`) lưu vào `results/eda/pipeline_overview.png`.
- **A1.3** `[Mục 2.1]`: Kiểm tra kỹ thuật `train.pickle`, `valid.pickle`, `test.pickle` và `label_names.csv` (số lượng mẫu, shape, dtype, giá trị pixel min/max, kiểm tra `NaN`/nhãn lỗi) và xuất bảng thống kê phân bố 43 lớp vào `results/eda/class_distribution.csv`.

#### Checklist nghiệm thu — Thành viên A
- [ ] `[Mục 1.1]` Cấu trúc thư mục chuẩn và file `requirements.txt` chạy được.
- [ ] `[Mục 1.1]` Có sơ đồ pipeline tổng thể rõ nét (`results/eda/pipeline_overview.png`) và tài liệu mô tả đặc điểm ảnh đầu vào.
- [ ] `[Mục 2.1]` Có số liệu chính xác về nguồn, số lượng mẫu, shape, tỷ lệ chia `train/valid/test` và file `results/eda/class_distribution.csv` không có `NaN`/nhãn ngoài `0–42`.

#### Nhiệm vụ Thành viên B (3 nhiệm vụ)
- **B1.1** *(Chuẩn bị chung)*: Cài đặt môi trường Python từ `requirements.txt` trên máy cá nhân và kiểm thử import toàn bộ thư viện không lỗi.  
  *🔗 Phụ thuộc: Cần **A1.1** hoàn thành file `requirements.txt`.*
- **B1.2** *(Chuẩn bị chung cho Mục 2.4 & 3.3)*: Đọc hiểu `archive/datasets_preparing.py` và lập bảng mô tả chi tiết sự khác biệt của 9 bộ `data0.pickle` – `data8.pickle`.
- **B1.3** `[Mục 3.3]`: Vẽ biểu đồ cột phân bố 43 lớp (chỉ ra lớp nhiều nhất/ít nhất) và lưới ảnh mẫu đại diện 43 loại biển báo kèm tên từ `label_names.csv`, đánh số hình rõ nét lưu vào `results/eda/`.  
  *🔗 Phụ thuộc: Cần **A1.3** xuất `results/eda/class_distribution.csv` (có thể vẽ lưới ảnh mẫu song song trước).*

#### Checklist nghiệm thu — Thành viên B
- [ ] Môi trường Python trên máy B import tất cả thư viện trong `requirements.txt` không lỗi.
- [ ] Có bảng mô tả rõ ý nghĩa kỹ thuật của từng file `data0.pickle` – `data8.pickle`.
- [ ] `[Mục 3.3]` Có biểu đồ phân bố 43 lớp và lưới ảnh 43 biển báo rõ nét, đánh số & chú thích đầy đủ trong `results/eda/`.

---

### PHASE 2: Tiền xử lý ảnh số & Tăng cường dữ liệu (Preprocessing & Augmentation)
**Mục tiêu:** Cài đặt đầy đủ các kỹ thuật Xử lý ảnh số (khử nhiễu, cân bằng histogram/CLAHE, chuẩn hóa, biến đổi hình học/augmentation), minh họa trước/sau và xử lý mất cân bằng lớp.

#### Nhiệm vụ Thành viên A (3 nhiệm vụ)
- **A2.1** `[Mục 1.2]`: Cài đặt & xuất ảnh minh họa trước/sau trên 5–10 ảnh mẫu (ảnh tối, ảnh mờ, ảnh chuẩn) qua từng bước: RGB → Grayscale → Khử nhiễu (Gaussian/Median) → Histogram Equalization / **CLAHE** → Chuẩn hóa (`/255.0`, Mean/STD từ `mean_image_*.pickle`, `std_*.pickle`), kèm giải thích lý do chọn từng kỹ thuật.
- **A2.2** `[Mục 1.2]`: Đóng gói module `src/preprocessing.py` (dùng chung cho huấn luyện & Demo, nhận ảnh bất kỳ, xuất tensor `32×32`) và viết pipeline **Data Augmentation** (`src/augmentation.py`) chỉ áp dụng trên tập Train (xoay nhẹ ±10°–15°, dịch chuyển, zoom, đổi sáng/tương phản — **không** lật ngang/dọc làm sai nhãn), kèm ảnh minh họa trước/sau Augmentation.
- **A2.3** `[Mục 2.1]`: Kiểm tra phân bố lớp trong `data0`–`data8` để xác nhận tình trạng cân bằng lớp; nếu tập train gốc mất cân bằng, cài đặt hàm cân bằng lớp (oversampling hoặc `class_weights`) và kiểm tra dữ liệu đầu ra sạch (không `NaN`/`Inf`).

#### Checklist nghiệm thu — Thành viên A
- [ ] `[Mục 1.2]` Có ảnh minh họa trước/sau các bước tiền xử lý và ảnh minh họa Data Augmentation lưu trong `results/preprocessing/`, kèm giải thích lý do chọn kỹ thuật (và lý do không lật ảnh).
- [ ] `[Mục 1.2]` Module `src/preprocessing.py` và `src/augmentation.py` chạy độc lập, trả về tensor `32×32` sạch (không `NaN`/`Inf`).
- [ ] `[Mục 2.1]` Có kết luận và xử lý cân bằng lớp cho tập dữ liệu Train.

#### Nhiệm vụ Thành viên B (2 nhiệm vụ)
- **B2.1** `[Mục 2.4]`: Viết code trích xuất đặc trưng xử lý ảnh truyền thống **HOG (Histogram of Oriented Gradients)** kết hợp **Color Histogram (HSV)** trên tập Train/Valid/Test để làm dữ liệu cho mô hình Baseline truyền thống.  
  *🔗 Phụ thuộc: Dùng đầu ra chuẩn hóa từ **A2.2** (`src/preprocessing.py`).*
- **B2.2** `[Mục 3.3]`: Trực quan hóa ảnh đặc trưng HOG và biểu đồ màu HSV của tối thiểu 3 biển báo tiêu biểu (Stop, Cấm đi ngược chiều, Giới hạn tốc độ), đánh số & chú thích lưu vào `results/baseline/`.

#### Checklist nghiệm thu — Thành viên B
- [ ] `[Mục 2.4]` Trích xuất và lưu thành công vector đặc trưng HOG (+ HSV) cho Train/Valid/Test.
- [ ] `[Mục 3.3]` Có hình ảnh minh họa đặc trưng HOG và biểu đồ HSV rõ nét, có chú thích trong `results/baseline/`.

---

### PHASE 3: Mô hình truyền thống (Baseline) & Thử nghiệm cải tiến tiền xử lý
**Mục tiêu:** Huấn luyện mô hình tham chiếu truyền thống (HOG + SVM/RF) và thực nghiệm cải tiến so sánh hiệu quả của các phương pháp tiền xử lý (`data0`–`data8`).

#### Nhiệm vụ Thành viên A (2 nhiệm vụ)
- **A3.1** `[Mục 1.4]`: Thiết kế 1 kiến trúc CNN chuẩn cố định (`src/cnn_baseline.py`) và chạy thực nghiệm so sánh hiệu năng trên tối thiểu 4 bộ dữ liệu tiền xử lý (`data0` RGB gốc vs `data3` RGB+Mean/STD vs `data6` Gray+LHE+`/255` vs `data8` Gray+LHE+Mean/STD).
- **A3.2** `[Mục 1.4]`: Tổng hợp bảng so sánh Train/Valid Accuracy & Loss giữa các bộ `data0`–`data8`, chốt bộ dữ liệu tiền xử lý tối ưu nhất và giải thích lý do cải tiến về mặt xử lý ảnh số.  
  *🔗 Phụ thuộc: Cần **A3.1** chạy xong cả 4 bộ dữ liệu.*

#### Checklist nghiệm thu — Thành viên A
- [ ] `[Mục 1.4]` Có file `src/cnn_baseline.py` và kết quả thực nghiệm trên tối thiểu 4 phiên bản tiền xử lý (`data0`, `data3`, `data6`, `data8`).
- [ ] `[Mục 1.4]` Có bảng so sánh & kết luận rõ bộ dữ liệu tiền xử lý nào cho hiệu quả cải tiến tốt nhất để bàn giao cho B huấn luyện mô hình chính.

#### Nhiệm vụ Thành viên B (2 nhiệm vụ)
- **B3.1** `[Mục 2.4]`: Huấn luyện ít nhất 1 mô hình ML truyền thống (**SVM** hoặc **Random Forest / KNN**) trên vector đặc trưng HOG (+ HSV), lưu mô hình vào `models/baseline_ml.pkl`.  
  *🔗 Phụ thuộc: Cần **B2.1** xuất xong vector đặc trưng.*
- **B3.2** `[Mục 2.4]`: Đánh giá mô hình Baseline truyền thống trên tập Valid/Test (Accuracy, Macro F1-score, thời gian suy đoán 1 ảnh / FPS), lưu Classification Report và Confusion Matrix vào `results/baseline/`.  
  *🔗 Phụ thuộc: Cần **B3.1** hoàn thành huấn luyện.*

#### Checklist nghiệm thu — Thành viên B
- [ ] `[Mục 2.4]` Huấn luyện xong mô hình ML truyền thống trên 43 lớp và lưu file `models/baseline_ml.pkl`.
- [ ] `[Mục 2.4]` Ghi nhận đầy đủ chỉ số Accuracy, Macro F1-score, tốc độ suy luận của Baseline trong `results/baseline/`.

---

### PHASE 4: Xây dựng & Huấn luyện mô hình Xử lý ảnh chính (CNN)
**Mục tiêu:** Cài đặt thành công mô hình CNN chính đạt độ chính xác cao (≥ 95%) trên 43 lớp, giải thích được nguyên lý và các tham số quan trọng.

#### Nhiệm vụ Thành viên A (1 nhiệm vụ)
- **A4.1** `[Mục 1.4]`: Thử nghiệm thêm cải tiến kết hợp hoặc tinh chỉnh bước tiền xử lý nâng cao (vd: CLAHE tùy chỉnh tham số `clipLimit` hoặc kết hợp đặc trưng cạnh/màu với CNN) nếu cần cải thiện các lớp khó, ghi nhận kết quả so sánh vào `results/ablation/`.  
  *🔗 Phụ thuộc: Tiếp nối kết quả từ **A3.2**.*

#### Checklist nghiệm thu — Thành viên A
- [ ] `[Mục 1.4]` Có ghi nhận kết quả thử nghiệm cải tiến tiền xử lý/đặc trưng so với phương pháp gốc trong `results/ablation/`.

#### Nhiệm vụ Thành viên B (2 nhiệm vụ)
- **B4.1** `[Mục 1.3]`: Thiết kế kiến trúc **CNN chính** (`src/cnn_model.py`, vd: Custom CNN nhiều tầng Conv2D + BatchNorm + MaxPool + Dropout, hoặc Transfer Learning nhẹ), giải thích rõ nguyên lý từng tầng và tham số quan trọng (kernel size, stride, learning rate, dropout rate).
- **B4.2** `[Mục 1.3]`: Huấn luyện mô hình CNN chính trên bộ dữ liệu tiền xử lý tối ưu nhất (kèm Data Augmentation từ A), áp dụng EarlyStopping, ReduceLROnPlateau, ModelCheckpoint đạt mục tiêu **≥ 95% Accuracy**; lưu trọng số `models/best_cnn_model.*`, `history.json` và vẽ Learning Curve.  
  *🔗 Phụ thuộc: Cần **A3.2** chốt bộ dữ liệu tiền xử lý tối ưu và **A2.2** cung cấp `src/augmentation.py`.*

#### Checklist nghiệm thu — Thành viên B
- [ ] `[Mục 1.3]` File `src/cnn_model.py` chạy ổn định, có tài liệu giải thích rõ nguyên lý và các tham số quan trọng của mô hình.
- [ ] `[Mục 1.3]` Mô hình chính đạt **≥ 95% Accuracy** trên Valid/Test, file `models/best_cnn_model.*` load lại dự đoán thành công và có biểu đồ Learning Curve không overfitting nghiêm trọng.

---

### PHASE 5: Thực nghiệm đánh giá, Phân tích lỗi & Kiểm thử độ bền vững
**Mục tiêu:** Đánh giá mô hình bằng đầy đủ độ đo (Accuracy, Precision/Recall/F1, FPS), phân tích Confusion Matrix, so sánh Baseline và kiểm thử độ bền vững với nhiễu/mờ/thiếu sáng/ablation.

#### Nhiệm vụ Thành viên A (2 nhiệm vụ)
- **A5.1** `[Mục 2.5]`: Viết script tạo tập kiểm thử giả lập điều kiện khác từ `test.pickle`: thay đổi ánh sáng (Low-light/chói), thêm nhiễu (Gaussian, Salt & Pepper), làm mờ (Motion/Gaussian Blur), xoay nhẹ/độ phân giải thấp.
- **A5.2** `[Mục 2.5]`: Chạy mô hình CNN tốt nhất trên các tập điều kiện xấu (so sánh **có** và **không có** bước tiền xử lý CLAHE/khử nhiễu) và chạy thí nghiệm **ablation** (loại bỏ từng thành phần tiền xử lý/augmentation), lưu biểu đồ & bảng kết quả vào `results/evaluation/`.  
  *🔗 Phụ thuộc: Cần **B4.2** bàn giao `models/best_cnn_model.*`.*

#### Checklist nghiệm thu — Thành viên A
- [ ] `[Mục 2.5]` Có script tạo đầy đủ 4 nhóm ảnh điều kiện xấu (ánh sáng, nhiễu, mờ, góc/độ phân giải) kèm ảnh minh họa.
- [ ] `[Mục 2.5]` Có bảng & biểu đồ đánh giá độ bền vững và kết quả thí nghiệm ablation trong `results/evaluation/`.

#### Nhiệm vụ Thành viên B (3 nhiệm vụ)
- **B5.1** `[Mục 2.2]`: Đánh giá mô hình CNN tốt nhất trên tập `test.pickle` gốc: thu thập **Accuracy, Precision, Recall, F1-score** cho từng lớp và **tốc độ xử lý (ms/ảnh & FPS)**, lưu `results/evaluation/test_report.csv`.  
  *🔗 Phụ thuộc: Cần **B4.2** hoàn thành lưu mô hình tốt nhất.*
- **B5.2** `[Mục 2.3]`: Vẽ **Confusion Matrix (43×43)** rõ nét, trích xuất **Top 5–10 cặp biển báo hay nhầm lẫn nhất** kèm ảnh minh họa các trường hợp dự đoán đúng/sai và phân tích nguyên nhân thất bại.  
  *🔗 Phụ thuộc: Cần **B5.1** hoàn thành dự đoán trên tập Test.*
- **B5.3** `[Mục 2.4]`: Lập bảng tổng kết so sánh toàn diện giữa: *ML truyền thống (HOG+SVM)* vs *CNN gốc chưa cải tiến (`data0`)* vs *CNN + Tiền xử lý cải tiến tốt nhất*.  
  *🔗 Phụ thuộc: Tổng hợp số liệu từ **B3.2** (Phase 3), **A3.2** (Phase 3) và **B5.1** (Phase 5).*

#### Checklist nghiệm thu — Thành viên B
- [ ] `[Mục 2.2]` Có file `results/evaluation/test_report.csv` ghi đầy đủ Accuracy, Precision, Recall, F1-score và tốc độ FPS/ms.
- [ ] `[Mục 2.3]` Có ảnh Confusion Matrix 43×43 rõ nét, ảnh minh họa trường hợp đúng/sai và phân tích nguyên nhân lỗi.
- [ ] `[Mục 2.4]` Có bảng so sánh định lượng đầy đủ giữa phương pháp truyền thống, mô hình gốc và mô hình cải tiến.

---

### PHASE 6: Xây dựng ứng dụng Demo (Ảnh, Video, Camera) & Kiểm thử thực tế
**Mục tiêu:** Đóng gói mô hình thành giao diện Demo hỗ trợ nạp ảnh, video hoặc camera, hiển thị kết quả và các ảnh trung gian của từng bước xử lý.

#### Nhiệm vụ Thành viên A (2 nhiệm vụ)
- **A6.1** `[Mục 2.5]`: Sưu tầm bộ **10–15 ảnh biển báo thực tế bên ngoài** (và/hoặc 1 đoạn video ngắn đường phố) đủ các loại biển phổ biến (Stop, Giới hạn tốc độ, Cấm rẽ...), lưu vào `app/sample_images/` kèm nhãn đúng để kiểm thử mở rộng ngoài tập GTSRB.
- **A6.2** `[Mục 2.5]`: Kiểm thử end-to-end ứng dụng Demo của B trên bộ ảnh/video thực tế (nhiều kích thước, định dạng `.jpg`/`.png`/`.mp4`), ghi nhận tỷ lệ đúng/sai và phản hồi bug.  
  *🔗 Phụ thuộc: Cần **B6.1** hoàn thành giao diện Demo chạy được.*

#### Checklist nghiệm thu — Thành viên A
- [ ] `[Mục 2.5]` Có bộ 10–15 ảnh thực tế (+ video mẫu nếu có) trong `app/sample_images/` kèm nhãn ground-truth.
- [ ] `[Mục 2.5]` Đã kiểm thử toàn bộ trên giao diện Demo và ghi lại bảng kết quả thực tế (độ chính xác trên ảnh ngoài tập GTSRB).

#### Nhiệm vụ Thành viên B (2 nhiệm vụ)
- **B6.1** `[Mục 1.5]`: Xây dựng giao diện Demo bằng **Streamlit** (hoặc **Gradio** / OpenCV) tại `app/app.py` hỗ trợ nạp **ảnh, video hoặc camera**, hiển thị trực quan: **Ảnh gốc → Các ảnh trung gian từng bước tiền xử lý (Grayscale, CLAHE, Normalized) → Kết quả Top-3 dự đoán + xác suất + FPS/ms**.  
  *🔗 Phụ thuộc: Import `src/preprocessing.py` từ **A2.2** và load `models/best_cnn_model.*` từ **B4.2**.*
- **B6.2** `[Mục 1.5]`: Sửa lỗi theo phản hồi của A, xử lý ngoại lệ (ảnh lỗi, kích thước bất kỳ, định dạng khác nhau), tối ưu UX và viết hướng dẫn chạy Demo bằng 1 câu lệnh (`streamlit run app/app.py`).  
  *🔗 Phụ thuộc: Cần phản hồi kiểm thử từ **A6.2**.*

#### Checklist nghiệm thu — Thành viên B
- [ ] `[Mục 1.5]` Ứng dụng Demo chạy mượt mà bằng 1 câu lệnh, hỗ trợ cả **nạp ảnh**, **video** và **camera**.
- [ ] `[Mục 1.5]` Giao diện hiển thị đầy đủ kết quả nhận dạng và các ảnh trung gian của từng bước xử lý ảnh số.
- [ ] `[Mục 1.5]` Không crash khi nạp ảnh kích thước/định dạng khác nhau và đã khắc phục mọi lỗi A báo cáo.

---

### PHASE 7: Tổng hợp Báo cáo, Slide & Chuẩn bị Vấn đáp
**Mục tiêu:** Hoàn thiện báo cáo Word/PDF đúng quy chuẩn học thuật (IEEE/APA), đầy đủ nội dung & hình ảnh theo phiếu điểm, và chuẩn bị video vấn đáp cho từng thành viên theo đúng mục được phân công.

#### Nhiệm vụ Thành viên A (3 nhiệm vụ)
- **A7.1** `[Mục 3.2]`: Viết nội dung báo cáo thể hiện rõ quá trình khảo sát, xây dựng và đánh giá giải pháp (cụ thể: phần Khảo sát dữ liệu GTSRB, Lý thuyết & Thực nghiệm Tiền xử lý ảnh số `1.1`–`1.2`, Cải tiến `1.4`, Đánh giá độ bền vững `2.5`).  
  *🔗 Phụ thuộc: Tổng hợp số liệu & hình ảnh từ Phase 1–6.*
- **A7.2** `[Mục 3.4 & 3.5]`: Rà soát toàn bộ báo cáo ghép chung: chuẩn hóa **trích dẫn & tài liệu tham khảo theo quy cách IEEE hoặc APA** (`Mục 3.4`), chỉnh sửa **hình thức trình bày đúng quy định và đảm bảo tính học thuật** (`Mục 3.5`).  
  *🔗 Phụ thuộc: Cần **B7.1** và **B7.2** hoàn thành phần viết & hình ảnh ghép vào bản thảo chung.*
- **A7.3** *(Vấn đáp)*: Thiết kế phần Slide của A và quay/chuẩn bị **trình bày vấn đáp riêng cho 8 mục của A** (`1.1, 1.2, 1.4, 2.1, 2.5, 3.2, 3.4, 3.5`) theo đúng quy định của phiếu điểm.

#### Checklist nghiệm thu — Thành viên A
- [ ] `[Mục 3.2]` Nội dung báo cáo thể hiện mạch lạc quá trình khảo sát → thử nghiệm → cải tiến → đánh giá giải pháp.
- [ ] `[Mục 3.4]` Mọi tài liệu tham khảo đều được trích dẫn đúng quy cách IEEE/APA cả trong nội dung và danh mục cuối báo cáo.
- [ ] `[Mục 3.5]` Toàn bộ báo cáo đồng nhất font chữ, lề, mục lục tự động, văn phong học thuật, không lỗi chính tả.
- [ ] Đã sẵn sàng phần trình bày/video vấn đáp cho đủ 8 mục của A (`1.1, 1.2, 1.4, 2.1, 2.5, 3.2, 3.4, 3.5`).

#### Nhiệm vụ Thành viên B (3 nhiệm vụ)
- **B7.1** `[Mục 3.1]`: Xây dựng khung báo cáo đầy đủ các chương theo yêu cầu (*Giới thiệu, Cơ sở lý thuyết xử lý ảnh, Phương pháp đề xuất, Thực nghiệm, Kết luận và hướng phát triển, Tài liệu tham khảo*) và viết phần Mô hình (`1.3`), Thực nghiệm & Phân tích lỗi (`2.2`–`2.4`), Demo (`1.5`), Kết luận.  
  *🔗 Phụ thuộc: Tổng hợp số liệu từ Phase 3–6 và phần viết của **A7.1**.*
- **B7.2** `[Mục 3.3]`: Kiểm tra và chèn đầy đủ **hình ảnh minh họa từng bước xử lý, sơ đồ, bảng biểu, thuật toán và kết quả thực nghiệm** rõ nét, **đánh số thứ tự và chú thích đầy đủ** (Hình 1, Hình 2, Bảng 1, Bảng 2…) trong toàn bộ báo cáo.  
  *🔗 Phụ thuộc: Cần hình ảnh từ cả A và B ở Phase 1–6.*
- **B7.3** *(Vấn đáp)*: Thiết kế phần Slide của B, quay **video backup phần Demo**, và quay/chuẩn bị **trình bày vấn đáp riêng cho 7 mục của B** (`1.3, 1.5, 2.2, 2.3, 2.4, 3.1, 3.3`) theo đúng quy định của phiếu điểm.

#### Checklist nghiệm thu — Thành viên B
- [ ] `[Mục 3.1]` Báo cáo có đầy đủ 100% các chương mục theo yêu cầu của phiếu điểm.
- [ ] `[Mục 3.3]` Toàn bộ hình ảnh, sơ đồ, bảng biểu trong báo cáo đều rõ nét, được đánh số và chú thích đầy đủ.
- [ ] Có video backup phần Demo chạy offline và sẵn sàng trình bày/video vấn đáp cho đủ 7 mục của B (`1.3, 1.5, 2.2, 2.3, 2.4, 3.1, 3.3`).

---

## 3. NHẬT KÝ TIẾN ĐỘ (WORKLOG TRACKING)

> *Hướng dẫn: Cập nhật bảng này sau mỗi buổi làm việc để theo dõi tiến độ và các điểm bàn giao phụ thuộc.*

| Ngày | Thành viên | Mã nhiệm vụ | Mục phiếu điểm | Công việc đã thực hiện | Kết quả / File cập nhật | Vướng mắc / Đang chờ ai |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| *VD: 31/12/2026* | *A* | *A1.1* | *Mục 1.1* | *Tạo cấu trúc thư mục và file `requirements.txt`* | *`requirements.txt`* | *Đã bàn giao cho B làm B1.1* |
| | | | | | | |
| | | | | | | |
| | | | | | | |

# WORKLOG & KẾ HOẠCH DỰ ÁN: NHẬN DẠNG TÍN HIỆU GIAO THÔNG (TRAFFIC SIGN RECOGNITION)

> **Môn học:** Xử lý ảnh số (Digital Image Processing) — **ThS. Phù Khắc Anh, FIT, HCMUTE**  
> **Đề tài 27:** Phân loại các loại biển báo giao thông (Recognition / Classification) — Ứng dụng cho xe tự hành  
> **Dataset hiện có (`archive/`):** GTSRB từ Kaggle gồm **43 lớp** (`label_names.csv`), ảnh `32×32` (`train.pickle`, `valid.pickle`, `test.pickle` và 9 bộ tiền xử lý sẵn `data0.pickle` – `data8.pickle` kèm `datasets_preparing.py`).  
> **Tài liệu ràng buộc bắt buộc:** Xem [RANG_BUOC_DU_AN.md](RANG_BUOC_DU_AN.md) *(tổng hợp từ `YeuCau_DoAn_XuLyAnh.pdf`, `Phieu_diem_Xu_ly_anh_cuoi_ky.xlsx` và 8 slide bài giảng trong `Slide-20261107T060104Z-1-001/`)*.  
> **Đối chiếu phiếu điểm:** Tổng thang điểm **330 điểm** (**15 mục** từ `1.1` đến `3.5`).

---

## 1. PHÂN CÔNG CHÍNH THỨC THEO PHIẾU ĐIỂM (`Phieu_diem_Xu_ly_anh_cuoi_ky.xlsx`)

> **Quy tắc bắt buộc:**  
> - Mỗi nội dung (`1.1` … `3.5`) **chỉ giao cho đúng 1 sinh viên** thực hiện và trình bày vấn đáp.  
> - Điểm tối đa mỗi sinh viên ở mỗi mục là **40 điểm** và tổng tối đa **100 điểm/sinh viên**.  
> - Bảng dưới đây chia **đều tuyệt đối 165đ vs 165đ**, đảm bảo ở cả 3 mục (1, 2, 3) mỗi thành viên đều đạt **≥ 45đ thang** (vượt trần 40đ/mục).

| Mục | Nội dung theo Phiếu điểm | Thang điểm | SV phụ trách | Giai đoạn thực hiện trong Worklog |
| :---: | :--- | :---: | :---: | :--- |
| **1.1** | Phân tích bài toán, đặc điểm ảnh đầu vào & xây dựng sơ đồ pipeline tổng thể | 20 | **Thành viên A** | Phase 1 |
| **1.2** | Cài đặt các bước tiền xử lý & tăng cường ảnh (khử nhiễu, histogram/CLAHE, chuẩn hóa, augmentation) có minh họa trước/sau | 20 | **Thành viên A** | Phase 2 |
| **1.3** | Cài đặt kỹ thuật/mô hình xử lý ảnh chính của đề tài (CNN 43 lớp), giải thích nguyên lý & tham số quan trọng | 30 | **Thành viên B** | Phase 4 |
| **1.4** | Đề xuất & triển khai cải tiến so với phương pháp gốc (tối ưu tiền xử lý `data0`–`data8`, Gamma/Homomorphic/CLAHE tùy chỉnh) | 20 | **Thành viên A** | Phase 3 & Phase 4 |
| **1.5** | Xây dựng giao diện/chương trình demo cho phép nạp ảnh, video hoặc camera, hiển thị kết quả & ảnh trung gian từng bước | 20 | **Thành viên B** | Phase 6 |
| **2.1** | Xây dựng bộ dữ liệu ảnh phù hợp: nguồn, số lượng, định dạng, ý nghĩa 43 lớp, chia train/valid/test, minh chứng ảnh | 20 | **Thành viên A** | Phase 1 & Phase 2 |
| **2.2** | Thực hiện thực nghiệm & thu thập kết quả bằng độ đo phù hợp (Accuracy, Precision/Recall/F1, tốc độ FPS/ms) | 25 | **Thành viên B** | Phase 5 |
| **2.3** | Phân tích kết quả định lượng & định tính: ma trận nhầm lẫn, ảnh minh họa đúng/sai, nguyên nhân thất bại | 20 | **Thành viên B** | Phase 5 |
| **2.4** | So sánh với phương pháp tham chiếu (baseline: HOG+SVM truyền thống, mô hình gốc chưa cải tiến) | 20 | **Thành viên B** | Phase 2, Phase 3 & Phase 5 |
| **2.5** | Đánh giá độ bền vững & mở rộng: ảnh điều kiện khác (ánh sáng, nhiễu, mờ, góc chụp), ảnh ngoài, thí nghiệm ablation | 25 | **Thành viên A** | Phase 5 & Phase 6 |
| **3.1** | Báo cáo đầy đủ 8 phần bắt buộc, **≥ 40 trang** (không tính phụ lục), có pseudo-code/mô tả thuật toán | 25 | **Thành viên B** | Phase 7 |
| **3.2** | Nội dung báo cáo thể hiện rõ quá trình khảo sát, xây dựng và đánh giá giải pháp | 20 | **Thành viên A** | Phase 7 |
| **3.3** | Hình ảnh minh họa từng bước xử lý, sơ đồ, bảng biểu, thuật toán & kết quả rõ nét, đánh số và chú thích đầy đủ | 25 | **Thành viên B** | Phase 7 |
| **3.4** | Trích dẫn và tài liệu tham khảo đầy đủ, **đúng quy cách IEEE**, có trích dẫn `[1]`, `[2]` trong nội dung | 20 | **Thành viên A** | Phase 7 |
| **3.5** | Hình thức trình bày báo cáo đúng quy định và đảm bảo tính học thuật (không đạo văn) | 20 | **Thành viên A** | Phase 7 |

### Tổng kết cân bằng điểm & số mục giữa 2 thành viên

| Thành viên | Mục 1 (Trần 40đ) | Mục 2 (Trần 40đ) | Mục 3 (Trần 40đ) | Tổng thang điểm | Số mục phụ trách |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **Thành viên A** | `1.1 + 1.2 + 1.4` = **60đ** | `2.1 + 2.5` = **45đ** | `3.2 + 3.4 + 3.5` = **60đ** | **165 / 330 điểm** | **8 mục** |
| **Thành viên B** | `1.3 + 1.5` = **50đ** | `2.2 + 2.3 + 2.4` = **65đ** | `3.1 + 3.3` = **50đ** | **165 / 330 điểm** | **7 mục** |

> **Quy ước ký hiệu trong Worklog:**  
> - `[Mục X.Y]` gắn ở đầu mỗi nhiệm vụ để đối chiếu chính xác với phiếu điểm.  
> - `🔗 Phụ thuộc:` Ghi rõ nhiệm vụ nào của thành viên còn lại cần xong trước; nếu không ghi thì làm **song song độc lập**.  
> - `📚 Bám sát Slide:` Chỉ rõ file slide bài giảng, thuật toán/công thức/hàm OpenCV giáo viên đã dạy để cài đặt đúng chuẩn môn học.  
> - `📌 Ràng buộc PDF:` Nhấn mạnh điều kiện bắt buộc từ `YeuCau_DoAn_XuLyAnh.pdf`.

---

## 2. KẾ HOẠCH CHI TIẾT TỪNG GIAI ĐOẠN (PHASES)

---

### PHASE 1: Khởi tạo môi trường, Phân tích bài toán & Xây dựng dữ liệu (EDA)
**Mục tiêu:** Cài đặt môi trường thống nhất, phân tích đặc điểm ảnh đầu vào, vẽ sơ đồ pipeline tổng thể, kiểm tra & thống kê đầy đủ bộ dữ liệu GTSRB 43 lớp kèm minh chứng hình ảnh `.png`.

#### Nhiệm vụ Xuân Nhật (3 nhiệm vụ)
- **A1.1** `[Mục 1.1]`: Tạo cấu trúc thư mục chuẩn (`configs/`, `src/`, `notebooks/`, `models/`, `results/`, `app/`, `scripts/`, `tests/`, `report/`) và file `requirements.txt` khớp môi trường thực tế (Python 3.14 + PyTorch, `numpy`, `opencv-python`, `matplotlib`, `scikit-learn`, `scikit-image`, `streamlit`, `tqdm`, `pandas`, `seaborn`, `pytest`).
- **A1.2** `[Mục 1.1]`: Phân tích bài toán, đặc điểm ảnh đầu vào & **vẽ sơ đồ pipeline tổng thể** (`results/eda/pipeline_overview.png`, 300 DPI) + viết tài liệu `results/eda/input_analysis.md`.  
  *📚 Bám sát Slide:* `lecture01-introduction_buoi1.pdf` (định nghĩa ảnh $f(x,y)$, pixel, Low/Mid/High-level vision, 10 bước xử lý ảnh) & `lecture02-digitalimagefundamentals_buoi2.pdf` (lấy mẫu & lượng tử hóa, độ phân giải không gian $M×N = 32×32$, mức xám 8-bit $L=2^8=256$, ảnh RGB 3 kênh vs Grayscale 1 kênh).  
  *📌 Ràng buộc PDF:* Phải ghi rõ **lý do chọn bài toán/mô hình**, **input–output**, **sơ đồ pipeline xử lý ảnh**.
- **A1.3** `[Mục 2.1]`: Kiểm tra kỹ thuật `train.pickle`, `valid.pickle`, `test.pickle` và `label_names.csv` (số lượng mẫu, shape, dtype, pixel min/max, `sizes`/`coords` của cả 3 tập, kiểm tra `NaN`/Inf/nhãn lỗi); xuất:
  1. `results/eda/class_distribution.csv` (đủ **43 lớp** kèm **tên tiếng Anh, ý nghĩa tiếng Việt & nhóm biển báo**).
  2. `results/eda/eda_summary.json`.
  3. **Bộ ảnh minh họa mẫu định dạng `.png`** trong `results/eda/sample_images/` (trích từ dataset thật để làm minh chứng dataset hợp lệ).  
  *📌 Ràng buộc PDF:* Yêu cầu 1 bắt buộc nêu **nguồn (Kaggle), quy trình thu thập/chuẩn bị (`datasets_preparing.py`), kích thước, định dạng (gốc `.ppm`, đóng gói `.pickle`, xuất minh họa `.png`), ý nghĩa từng lớp (0–42), tỷ lệ train/val/test và minh chứng hình ảnh**.

#### Checklist nghiệm thu
- [x] `[Mục 1.1]` Cấu trúc thư mục chuẩn và file `requirements.txt` khớp môi trường Python hiện tại (đã tách rõ gói đã cài và gói cần cài thêm khi có mạng).
- [x] `[Mục 1.1]` Có sơ đồ pipeline tổng thể rõ nét (`results/eda/pipeline_overview.png`) bám sát thuật toán trong slide và tài liệu `results/eda/input_analysis.md` (có bảng giải nghĩa đủ 43 lớp tiếng Việt, định dạng ảnh, `sizes`/`coords` cả 3 tập, liên hệ Lecture 01 & 02).
- [x] `[Mục 2.1]` Có số liệu chính xác về nguồn Kaggle, quy trình `datasets_preparing.py`, số lượng mẫu, shape, tỷ lệ `train/valid/test`, file `results/eda/class_distribution.csv` (43 dòng, 0 `NaN`, nhãn `0–42`), `results/eda/eda_summary.json` và ảnh mẫu `.png` trong `results/eda/sample_images/`.

#### Nhiệm vụ ... (3 nhiệm vụ)
- **B1.1** *(Chuẩn bị chung)*: Cài đặt môi trường Python từ `requirements.txt` trên máy cá nhân và kiểm thử import toàn bộ thư viện không lỗi.  
  *🔗 Phụ thuộc: Cần **A1.1** hoàn thành file `requirements.txt`.*
- **B1.2** *(Chuẩn bị chung cho Mục 2.4 & 3.3)*: Đọc hiểu `archive/datasets_preparing.py` và lập bảng mô tả chi tiết sự khác biệt của 9 bộ `data0.pickle` – `data8.pickle`.  
  *📚 Bám sát Slide:* `lecture03-filteringinspatialdomain.pdf` (liên hệ chuẩn hóa `/255`, Mean/STD và Local Histogram Equalization trong `data5`–`data8`).
- **B1.3** `[Mục 3.3]`: Vẽ biểu đồ cột phân bố 43 lớp (chỉ ra lớp nhiều nhất/ít nhất) và lưới ảnh mẫu đại diện 43 loại biển báo kèm tên từ `label_names.csv`, đánh số hình & chú thích rõ nét lưu vào `results/eda/`.  
  *🔗 Phụ thuộc: Cần **A1.3** xuất `results/eda/class_distribution.csv` (có thể vẽ lưới ảnh mẫu song song trước).*  
  *📌 Ràng buộc PDF:* Hình ảnh minh họa dataset rõ nét phục vụ Chương 3 báo cáo.

#### Checklist nghiệm thu
- [ ] Môi trường Python import tất cả thư viện trong `requirements.txt` không lỗi.
- [ ] Có bảng mô tả rõ ý nghĩa kỹ thuật của từng file `data0.pickle` – `data8.pickle`.
- [ ] `[Mục 3.3]` Có biểu đồ phân bố 43 lớp và lưới ảnh 43 biển báo rõ nét, đánh số & chú thích đầy đủ trong `results/eda/`.

---

### PHASE 2: Tiền xử lý ảnh số & Tăng cường dữ liệu (Preprocessing & Augmentation)
**Mục tiêu:** Cài đặt đầy đủ các kỹ thuật Xử lý ảnh số đã học trên lớp (lọc nhiễu, biến đổi cường độ/Gamma, Histogram Equalization/CLAHE, chuẩn hóa, Augmentation bảo toàn nhãn), minh họa trước/sau và xử lý mất cân bằng lớp.

#### Nhiệm vụ ... (3 nhiệm vụ)
- **A2.1** `[Mục 1.2]`: Cài đặt & xuất ảnh minh họa trước/sau trên 5–10 ảnh mẫu (ảnh tối, ảnh mờ, ảnh chuẩn) qua từng bước: RGB → Grayscale → Lọc nhiễu (Gaussian / Median) → Biến đổi cường độ (Gamma / Contrast Stretching LUT) → **Global Histogram Equalization** vs **CLAHE** → Chuẩn hóa (`/255.0`, Mean/STD từ `mean_image_*.pickle`, `std_*.pickle`), kèm giải thích công thức & lý do chọn từng kỹ thuật.  
  *📚 Bám sát Slide:*
  - `gioi_thieu_opencv.pdf`: `cv2.cvtColor(BGR2GRAY)`, `cv2.resize`, `cv2.blur`, `cv2.GaussianBlur`, `cv2.medianBlur`.
  - `lecture03-filteringinspatialdomain.pdf` (trang 68–75): `cv2.pow` (**Gamma**, vd $\gamma=0.5$ cho ảnh tối), `cv2.LUT` (**Contrast stretching**), `cv2.calcHist`, `cv2.equalizeHist`, **`cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8)).apply()`** *(so sánh với `(4,4)` phù hợp ảnh `32×32`)*, `cv2.normalize`.
- **A2.2** `[Mục 1.2]`: Hoàn thiện các class tách riêng trong `src/preprocessing/` (`GrayscaleConverter`, `NoiseFilter`, `ContrastEnhancer`, `ImageNormalizer`, `PreprocessingPipeline`) và `ImageAugmentor` (`src/preprocessing/image_augmentor.py`) chỉ áp dụng trên tập Train (xoay nhẹ ±10°–15°, dịch chuyển, zoom, đổi sáng/tương phản — **tuyệt đối KHÔNG lật ngang/dọc**), xuất ảnh minh họa trước/sau Augmentation.  
  *📌 Ràng buộc PDF:* Giải thích rõ trong báo cáo lý do **không dùng Flip** với biển báo có hướng; không rò rỉ dữ liệu sang Valid/Test.
- **A2.3** `[Mục 2.1]`: Kiểm tra phân bố lớp trong `data0`–`data8` để xác nhận đã cân bằng lớp chưa; hoàn thiện `ClassBalancer` (`src/data/class_balancer.py`) cho tập Train (class weights hoặc oversampling) và kiểm tra dữ liệu đầu ra sạch (không `NaN`/`Inf`).

#### Checklist nghiệm thu
- [ ] `[Mục 1.2]` Có ảnh minh họa trước/sau các bước tiền xử lý (kèm biểu đồ Histogram trước/sau bằng `cv2.calcHist`) và ảnh minh họa Data Augmentation lưu trong `results/preprocessing/`, giải thích rõ lý do chọn kỹ thuật & lý do không lật ảnh.
- [ ] `[Mục 1.2]` Toàn bộ module trong `src/preprocessing/` chạy độc lập, trả về tensor `32×32` sạch (không `NaN`/`Inf`) và xuất được ảnh trung gian từng bước cho Demo.
- [ ] `[Mục 2.1]` Có kết luận và xử lý cân bằng lớp chỉ áp dụng trên tập Train (`ClassBalancer`).

#### Nhiệm vụ ... (2 nhiệm vụ)
- **B2.1** `[Mục 2.4]`: Hoàn thiện `HOGExtractor`, `HSVHistogramExtractor`, `FeatureFusion` (`src/features/`) trích xuất đặc trưng **HOG** kết hợp **Color Histogram (HSV)** trên Train/Valid/Test làm dữ liệu Baseline truyền thống. *(Có thể thử thêm **Hu Moments / LBPH / SIFT** hoặc **PCA** giảm chiều để so sánh.)*  
  *🔗 Phụ thuộc: Dùng đầu ra chuẩn hóa từ **A2.2** (`PreprocessingPipeline`).*  
  *📚 Bám sát Slide:* `Chuong6_Trich_Dac_Diem.pdf` (**HOG**: chia cell `8×8` — so sánh với `4×4` do ảnh nhỏ `32×32`, gradient $G_x, G_y$, biên độ $m=\sqrt{G_x^2+G_y^2}$, hướng $\theta=\arctan(G_y/G_x)$, histogram theo block; đồng thời slide có dạy **Hu Moments** $\phi_1..\phi_7$, **PCA/LDA/LBPH**, **SIFT/SURF**). Có thể kết hợp minh họa biên theo `xu-ly-anh_phanvung_anh.pdf` (`cv2.Sobel`, `cv2.Canny`).
- **B2.2** `[Mục 3.3]`: Hoàn thiện `FeatureVisualizer` trực quan hóa ảnh đặc trưng HOG, biên Sobel/Canny và biểu đồ màu HSV của tối thiểu 3 biển báo tiêu biểu (Stop, Cấm đi ngược chiều, Giới hạn tốc độ), đánh số & chú thích lưu vào `results/baseline/`.

#### Checklist nghiệm thu
- [ ] `[Mục 2.4]` Trích xuất và lưu thành công vector đặc trưng HOG (+ HSV) cho Train/Valid/Test, có ghi chú tham số so với slide Chương 6.
- [ ] `[Mục 3.3]` Có hình ảnh minh họa đặc trưng HOG, biên/cạnh và biểu đồ HSV rõ nét, có chú thích trong `results/baseline/`.

---

### PHASE 3: Mô hình truyền thống (Baseline) & Thử nghiệm cải tiến tiền xử lý
**Mục tiêu:** Huấn luyện mô hình tham chiếu truyền thống (HOG + SVM/RF) và thực nghiệm cải tiến so sánh hiệu quả giữa các phương pháp tiền xử lý (`data0`–`data8` & các kỹ thuật trong slide).

#### Nhiệm vụ ... (2 nhiệm vụ)
- **A3.1** `[Mục 1.4]`: Hoàn thiện `CNNBaseline` (`src/models/cnn_baseline.py`) và `PreprocessingAblationRunner` (`src/training/preprocessing_ablation.py`), chạy thực nghiệm so sánh hiệu năng trên tối thiểu 4 bộ tiền xử lý (`data0` RGB gốc vs `data3` RGB+Mean/STD vs `data6` Gray+LHE+`/255` vs `data8` Gray+LHE+Mean/STD).  
  *📚 Bám sát Slide:* `lecture03-filteringinspatialdomain.pdf` (so sánh ảnh gốc vs Local Histogram Equalization vs chuẩn hóa Mean/STD).
- **A3.2** `[Mục 1.4]`: Tổng hợp bảng so sánh Train/Valid Accuracy & Loss giữa các bộ `data0`–`data8`, chốt bộ dữ liệu tiền xử lý tối ưu nhất và giải thích lý do cải tiến về mặt xử lý ảnh số.  
  *🔗 Phụ thuộc: Cần **A3.1** chạy xong cả 4 bộ dữ liệu.*  
  *📌 Ràng buộc PDF:* Yêu cầu 5 bắt buộc có **bảng so sánh giữa các kỹ thuật preprocessing**.

#### Checklist nghiệm thu
- [ ] `[Mục 1.4]` Có `CNNBaseline` chạy được trên cả 1 kênh và 3 kênh, kèm kết quả thực nghiệm tối thiểu 4 phiên bản (`data0`, `data3`, `data6`, `data8`).
- [ ] `[Mục 1.4]` Có bảng so sánh & kết luận rõ bộ dữ liệu tiền xử lý nào cho hiệu quả cải tiến tốt nhất để bàn giao cho B huấn luyện mô hình chính.

#### Nhiệm vụ ... (2 nhiệm vụ)
- **B3.1** `[Mục 2.4]`: Hoàn thiện `SVMClassifier` (và tùy chọn `RFClassifier`) cùng `MLTrainer`, huấn luyện mô hình ML truyền thống trên vector đặc trưng HOG (+ HSV), lưu vào `models/baseline/baseline_ml.pkl`.  
  *🔗 Phụ thuộc: Cần **B2.1** xuất xong vector đặc trưng.*  
  *📚 Bám sát Slide:* `Chuong6_Trich_Dac_Diem.pdf` (ứng dụng đặc trưng đã trích để phân loại ảnh).
- **B3.2** `[Mục 2.4]`: Đánh giá mô hình Baseline truyền thống trên tập Valid/Test (Accuracy, Precision/Recall/F1-score, thời gian train & suy đoán 1 ảnh / FPS), lưu Classification Report & Confusion Matrix vào `results/baseline/`.  
  *🔗 Phụ thuộc: Cần **B3.1** hoàn thành huấn luyện.*

#### Checklist nghiệm thu
- [ ] `[Mục 2.4]` Huấn luyện xong mô hình ML truyền thống trên 43 lớp và lưu file `models/baseline/baseline_ml.pkl`.
- [ ] `[Mục 2.4]` Ghi nhận đầy đủ Accuracy, Precision, Recall, Macro F1-score, thời gian train & FPS/ms suy luận của Baseline trong `results/baseline/`.

---

### PHASE 4: Xây dựng & Huấn luyện mô hình Xử lý ảnh chính (CNN)
**Mục tiêu:** Cài đặt thành công mô hình CNN chính (PyTorch) đạt độ chính xác cao (≥ 95%) trên 43 lớp, giải thích rõ lý do chọn, input–output, tham số & pseudo-code.

#### Nhiệm vụ ... (1 nhiệm vụ)
- **A4.1** `[Mục 1.4]`: Thử nghiệm thêm cải tiến tiền xử lý nâng cao so với phương pháp gốc và ghi kết quả vào `results/ablation/`:
  1. Tinh chỉnh tham số **CLAHE** (`clipLimit`, `tileGridSize=(4,4)` vs `(8,8)`) và **Gamma** (`cv2.pow`, $\gamma=0.5$ cho ảnh tối).
  2. *(Tùy chọn mở rộng theo Slide)* Thử nghiệm **Homomorphic filtering** hoặc **Gaussian Lowpass/Highpass (FFT)** trên nhóm ảnh tối/mờ.  
  *🔗 Phụ thuộc: Tiếp nối kết quả từ **A3.2**.*  
  *📚 Bám sát Slide:* `lecture03-filteringinspatialdomain.pdf` (Gamma, LUT, CLAHE trang 73–75) & `lecture04-filteringinfrequencydomain_tuan03.pdf` (FFT shift, GLPF/GHPF, **Homomorphic filtering** tách chiếu sáng & phản xạ).

#### Checklist nghiệm thu
- [ ] `[Mục 1.4]` Có bảng ghi nhận kết quả thử nghiệm cải tiến tiền xử lý (CLAHE/Gamma/tùy chọn miền tần số) so với phương pháp gốc trong `results/ablation/`.

#### Nhiệm vụ ... (2 nhiệm vụ)
- **B4.1** `[Mục 1.3]`: Hoàn thiện `TrafficSignCNN` (`src/models/cnn_model.py`, PyTorch: Conv2d + BatchNorm2d + ReLU + MaxPool2d + Dropout), tài liệu hóa rõ **vì sao chọn mô hình**, **input–output shape**, **kiến trúc từng tầng**, **pseudo-code**, và các tham số quan trọng.  
  *📌 Ràng buộc PDF:* Yêu cầu 2 bắt buộc nêu rõ **Vì sao chọn mô hình**, **Input–Output**, và **Epoch, Batch size, Optimizer, Learning rate**.
- **B4.2** `[Mục 1.3]`: Hoàn thiện `CNNTrainer` (`src/training/cnn_trainer.py`), huấn luyện `TrafficSignCNN` trên bộ tiền xử lý tối ưu nhất kèm `ImageAugmentor` (chỉ tập Train), EarlyStopping, ReduceLROnPlateau, Checkpoint đạt mục tiêu **≥ 95% Accuracy**; lưu trọng số `models/cnn/`, `history.json` (ghi rõ epoch, batch size, optimizer, lr) và vẽ Learning Curve (Loss & Accuracy).  
  *🔗 Phụ thuộc: Cần **A3.2** chốt bộ dữ liệu tiền xử lý tối ưu và **A2.2** cung cấp `ImageAugmentor`.*

#### Checklist nghiệm thu
- [ ] `[Mục 1.3]` `TrafficSignCNN` chạy ổn định, có giải thích đầy đủ lý do chọn, input–output, nguyên lý & tham số quan trọng.
- [ ] `[Mục 1.3]` Mô hình chính đạt **≥ 95% Accuracy** trên Valid/Test; lưu trọng số `models/cnn/` load lại dự đoán thành công; có `history.json` (epoch, batch size, optimizer, learning rate) và **biểu đồ Loss & Accuracy** không overfitting nghiêm trọng.

---

### PHASE 5: Thực nghiệm đánh giá, Phân tích lỗi & Kiểm thử độ bền vững
**Mục tiêu:** Đánh giá mô hình bằng đầy đủ độ đo (Accuracy, Precision/Recall/F1, FPS), phân tích Confusion Matrix, so sánh Baseline & kiểm thử độ bền vững với nhiễu/mờ/thiếu sáng/ablation.

#### Nhiệm vụ ... (2 nhiệm vụ)
- **A5.1** `[Mục 2.5]`: Hoàn thiện `CorruptionGenerator` (`src/evaluation/corruption_generator.py`) tạo tập kiểm thử giả lập điều kiện xấu từ `test.pickle`: thay đổi ánh sáng (Low-light/chói), thêm nhiễu (Gaussian, Salt & Pepper), làm mờ (Motion/Gaussian Blur), xoay nhẹ & hạ độ phân giải.  
  *📚 Bám sát Slide:* `gioi_thieu_opencv.pdf` (làm mờ `GaussianBlur`, `medianBlur`), `lecture03` (biến đổi độ sáng/Gamma), `lecture04` (suy giảm tần số cao khi làm mờ ảnh).
- **A5.2** `[Mục 2.5]`: Hoàn thiện `RobustnessEvaluator` (`src/evaluation/robustness_evaluator.py`), chạy mô hình CNN tốt nhất trên các tập điều kiện xấu (so sánh **có** và **không có** tiền xử lý CLAHE/Gamma/khử nhiễu) và chạy thí nghiệm **ablation** (loại bỏ từng thành phần tiền xử lý/augmentation), lưu bảng & biểu đồ vào `results/evaluation/`.  
  *🔗 Phụ thuộc: Cần **B4.2** bàn giao trọng số mô hình CNN tốt nhất.*

#### Checklist nghiệm thu
- [ ] `[Mục 2.5]` Có script tạo đầy đủ 4 nhóm ảnh điều kiện xấu (ánh sáng, nhiễu, mờ, góc/độ phân giải) kèm ảnh minh họa.
- [ ] `[Mục 2.5]` Có bảng & biểu đồ đánh giá độ bền vững (có vs không tiền xử lý) và kết quả thí nghiệm ablation trong `results/evaluation/`.

#### Nhiệm vụ ... (3 nhiệm vụ)
- **B5.1** `[Mục 2.2]`: Hoàn thiện `MetricsEvaluator` (`src/evaluation/metrics_evaluator.py`), đánh giá mô hình CNN tốt nhất trên tập `test.pickle` gốc: thu thập **Accuracy, Precision, Recall, F1-score** cho từng lớp và **tốc độ xử lý (`ms/ảnh` & `FPS`)**, lưu `results/evaluation/test_report.csv`.  
  *🔗 Phụ thuộc: Cần **B4.2** hoàn thành lưu mô hình tốt nhất.*
- **B5.2** `[Mục 2.3]`: Hoàn thiện `ConfusionAnalyzer`, vẽ **Confusion Matrix (43×43)** rõ nét, trích xuất **Top 5–10 cặp biển báo hay nhầm lẫn nhất**, xuất ảnh minh họa **ảnh gốc → sau xử lý → dự đoán** (cả **đúng** và **sai**) và phân tích nguyên nhân thất bại, hạn chế dataset & hướng cải thiện.  
  *🔗 Phụ thuộc: Cần **B5.1** hoàn thành dự đoán trên tập Test.*  
  *📌 Ràng buộc PDF:* Yêu cầu 5 bắt buộc phân tích **vì sao tốt/xấu, lỗi thường gặp, hạn chế dataset, hướng cải thiện**.
- **B5.3** `[Mục 2.4]`: Hoàn thiện `ModelComparator`, lập bảng tổng kết so sánh **giữa các mô hình** (*ML truyền thống HOG+SVM/RF* vs *CNNBaseline gốc `data0`* vs *TrafficSignCNN + Tiền xử lý tối ưu*).  
  *🔗 Phụ thuộc: Tổng hợp số liệu từ **B3.2**, **A3.2** và **B5.1**.*  
  *📌 Ràng buộc PDF:* Kết hợp với bảng so sánh preprocessing của A3.2 để đủ **2 bảng so sánh bắt buộc**.

#### Checklist nghiệm thu
- [ ] `[Mục 2.2]` Có `results/evaluation/test_report.csv` ghi đầy đủ Accuracy, Precision, Recall, F1-score và tốc độ `ms/ảnh` & `FPS`.
- [ ] `[Mục 2.3]` Có ảnh Confusion Matrix 43×43 rõ nét, ảnh minh họa các ca đúng/sai (ảnh gốc → sau xử lý → dự đoán) và phân tích nguyên nhân lỗi/hạn chế dataset/hướng cải thiện.
- [ ] `[Mục 2.4]` Có bảng so sánh định lượng đầy đủ giữa các mô hình (ML truyền thống vs CNN gốc vs CNN cải tiến).

---

### PHASE 6: Xây dựng ứng dụng Demo (Ảnh, Video, Camera) & Kiểm thử thực tế
**Mục tiêu:** Đóng gói mô hình thành ứng dụng Streamlit trực quan chạy được trực tiếp khi bảo vệ, hỗ trợ nạp ảnh, video hoặc camera, hiển thị kết quả + xác suất + các ảnh trung gian.

#### Nhiệm vụ ... (2 nhiệm vụ)
- **A6.1** `[Mục 2.5]`: Sưu tầm bộ **10–15 ảnh biển báo thực tế bên ngoài** (và/hoặc 1 đoạn video ngắn đường phố) đủ các loại biển phổ biến, lưu vào `app/sample_images/` kèm file nhãn ground-truth để kiểm thử mở rộng ngoài tập GTSRB.
- **A6.2** `[Mục 2.5]`: Kiểm thử end-to-end ứng dụng Demo của B trên bộ ảnh/video thực tế (nhiều kích thước, định dạng `.jpg`/`.png`/`.mp4`), ghi nhận tỷ lệ đúng/sai và phản hồi bug.  
  *🔗 Phụ thuộc: Cần **B6.1** hoàn thành giao diện Demo chạy được.*

#### Checklist nghiệm thu
- [ ] `[Mục 2.5]` Có đủ 10–15 ảnh thực tế (+ video mẫu nếu có) trong `app/sample_images/` kèm nhãn ground-truth.
- [ ] `[Mục 2.5]` Đã kiểm thử toàn bộ trên giao diện Demo và ghi lại bảng kết quả thực tế (độ chính xác ngoài tập GTSRB).

#### Nhiệm vụ ... (2 nhiệm vụ)
- **B6.1** `[Mục 1.5]`: Hoàn thiện `TrafficSignPredictor`, `VideoProcessor` và giao diện Streamlit (`app/app.py`) hỗ trợ nạp **ảnh từ máy, video hoặc camera**, chạy **toàn bộ pipeline** và hiển thị: **Ảnh gốc → Các ảnh trung gian từng bước tiền xử lý → Top-3 nhãn dự đoán + score xác suất + FPS/ms**.  
  *🔗 Phụ thuộc: Import `PreprocessingPipeline` từ **A2.2** và load trọng số mô hình tốt nhất từ **B4.2**.*  
  *📚 Bám sát Slide (tùy chọn nâng cao phát hiện vùng biển báo trên ảnh/video toàn cảnh):* `xu-ly-anh_hinhthai_tuan05_buoi1.pdf` (`MORPH_OPEN`/`MORPH_CLOSE` làm sạch mask, `cv2.findContours` lấy bounding box) & `xu-ly-anh_phanvung_anh.pdf` (ngưỡng hóa màu HSV / `Otsu` / `Canny`).
- **B6.2** `[Mục 1.5]`: Sửa lỗi theo phản hồi của A, xử lý ngoại lệ (ảnh lỗi, kích thước bất kỳ, định dạng khác nhau), tối ưu UX và viết hướng dẫn chạy Demo bằng 1 câu lệnh (`streamlit run app/app.py`).  
  *🔗 Phụ thuộc: Cần phản hồi kiểm thử từ **A6.2**.*

#### Checklist nghiệm thu
- [ ] `[Mục 1.5]` Ứng dụng Demo chạy trực tiếp bằng 1 câu lệnh, hỗ trợ nạp **ảnh**, **video** và **camera**.
- [ ] `[Mục 1.5]` Chạy toàn bộ pipeline tiền xử lý và hiển thị rõ các ảnh trung gian, label dự đoán, Top-3 xác suất và tốc độ ms/FPS.
- [ ] `[Mục 1.5]` Không crash khi nạp ảnh kích thước/định dạng khác nhau và đã sửa xong lỗi A phản hồi.

---

### PHASE 7: Tổng hợp Báo cáo (≥ 40 trang, Chuẩn IEEE), Slide & Vấn đáp
**Mục tiêu:** Hoàn thiện báo cáo khoa học **đủ 8 phần bắt buộc, tối thiểu 40 trang (không tính phụ lục), có pseudo-code, trích dẫn IEEE**, slide thuyết trình và video/kịch bản vấn đáp riêng từng mục.

#### Nhiệm vụ ... (3 nhiệm vụ)
- **A7.1** `[Mục 3.2]`: Viết nội dung báo cáo thể hiện rõ quá trình khảo sát → xây dựng → cải tiến → đánh giá giải pháp: Chương 2 (*Tổng quan lý thuyết xử lý ảnh* theo 8 file slide), Chương 3 (*Mô tả bài toán & dataset GTSRB 43 lớp*), phần Tiền xử lý/Cải tiến (`1.1, 1.2, 1.4`) và Đánh giá độ bền vững/ablation (`2.5`), kèm **pseudo-code** các thuật toán đã cài đặt.  
  *🔗 Phụ thuộc: Tổng hợp số liệu, công thức & ảnh từ Phase 1–6.*  
  *📚 Bám sát Slide:* Trình bày đúng công thức/tham số từ `lecture01`, `lecture02`, `gioi_thieu_opencv`, `lecture03`, `lecture04`, `hinhthai`, `phanvung_anh`, `Chuong6_Trich_Dac_Diem`.
- **A7.2** `[Mục 3.4 & 3.5]`: Rà soát toàn bộ báo cáo ghép chung:
  1. Chuẩn hóa **trích dẫn trong nội dung (`[1]`, `[2]`...) và danh mục Tài liệu tham khảo đúng chuẩn IEEE** (`Mục 3.4` — **bắt buộc IEEE theo PDF**).
  2. Kiểm tra **độ dài ≥ 40 trang (không tính phụ lục)**, định dạng, mục lục tự động, văn phong học thuật và **không đạo văn** (`Mục 3.5`).  
  *🔗 Phụ thuộc: Cần **B7.1** và **B7.2** hoàn thành ghép vào bản thảo chung.*
- **A7.3** *(Vấn đáp)*: Thiết kế nửa đầu Slide thuyết trình và chuẩn bị/quay **trình bày vấn đáp riêng cho 8 mục của A** (`1.1, 1.2, 1.4, 2.1, 2.5, 3.2, 3.4, 3.5`).

#### Checklist nghiệm thu
- [ ] `[Mục 3.2]` Nội dung báo cáo mạch lạc, có **pseudo-code / công thức** bám sát 8 slide bài giảng và thể hiện rõ quá trình cải tiến/đánh giá.
- [ ] `[Mục 3.4]` **100% tài liệu tham khảo & hình/nội dung mượn nguồn được trích dẫn đúng chuẩn IEEE** (không sót nguồn).
- [ ] `[Mục 3.5]` Báo cáo đạt **≥ 40 trang (không tính phụ lục)**, đồng nhất font/lề/mục lục, văn phong học thuật.
- [ ] Đã sẵn sàng phần trình bày/video vấn đáp cho đủ 8 mục (`1.1, 1.2, 1.4, 2.1, 2.5, 3.2, 3.4, 3.5`).

#### Nhiệm vụ ... (3 nhiệm vụ)
- **B7.1** `[Mục 3.1]`: Xây dựng khung báo cáo **đúng 8 phần bắt buộc** (*1. Giới thiệu đề tài, 2. Tổng quan lý thuyết xử lý ảnh, 3. Mô tả bài toán & dataset, 4. Phương pháp đề xuất/mô hình, 5. Thí nghiệm – kết quả – so sánh, 6. Demo ứng dụng, 7. Kết luận & hướng phát triển, 8. Tài liệu tham khảo IEEE*) và viết phần Mô hình (`1.3`), Thực nghiệm & Phân tích lỗi (`2.2`–`2.4`), Demo (`1.5`), Kết luận; kèm **pseudo-code** mô hình & HOG/CNN.  
  *🔗 Phụ thuộc: Tổng hợp số liệu từ Phase 3–6 và phần viết của **A7.1**.*
- **B7.2** `[Mục 3.3]`: Kiểm tra và chèn đầy đủ **hình ảnh minh họa từng bước xử lý, sơ đồ, bảng biểu, pseudo-code/thuật toán và kết quả thực nghiệm** rõ nét, **đánh số thứ tự và chú thích đầy đủ** (`Hình 1`, `Bảng 1`...) trong toàn bộ báo cáo.  
  *🔗 Phụ thuộc: Cần hình ảnh từ cả A và B ở Phase 1–6.*
- **B7.3** *(Vấn đáp)*: Thiết kế nửa sau Slide thuyết trình, quay **video backup phần Demo** chạy offline, và chuẩn bị/quay **trình bày vấn đáp riêng cho 7 mục của B** (`1.3, 1.5, 2.2, 2.3, 2.4, 3.1, 3.3`).

#### Checklist nghiệm thu
- [ ] `[Mục 3.1]` Báo cáo đầy đủ **8 phần bắt buộc đúng thứ tự**, có pseudo-code & thông số huấn luyện (epoch, batch size, optimizer, lr).
- [ ] `[Mục 3.3]` Toàn bộ hình ảnh minh họa, sơ đồ, bảng biểu đều rõ nét, đánh số & chú thích đầy đủ.
- [ ] Có video backup phần Demo offline và sẵn sàng trình bày/video vấn đáp cho đủ 7 mục (`1.3, 1.5, 2.2, 2.3, 2.4, 3.1, 3.3`).

---

## 3. NHẬT KÝ TIẾN ĐỘ (WORKLOG TRACKING)

> *Hướng dẫn: Cập nhật bảng này sau mỗi buổi làm việc để theo dõi tiến độ và các điểm bàn giao phụ thuộc.*

| Ngày | Thành viên | Mã nhiệm vụ | Mục phiếu điểm | Công việc đã thực hiện | Kết quả / File cập nhật | Vướng mắc / Đang chờ ai |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| *VD: 31/12/2026* | *A* | *A1.1* | *Mục 1.1* | *Tạo cấu trúc thư mục và file `requirements.txt`* | *`requirements.txt`* | *Đã bàn giao cho B làm B1.1* |
| 30/12/2026 | A | A1.1, A1.2, A1.3 | Mục 1.1 & 2.1 | Đối chiếu `YeuCau_DoAn_XuLyAnh.pdf` & 8 slide bài giảng; tạo `RANG_BUOC_DU_AN.md`; cập nhật `worklog.md` gắn chú thích slide & chuẩn IEEE/≥40 trang; nâng cấp `DatasetInspector` (thêm `SignNameVi`, `Group`, `bit_depth`, xuất 43 ảnh mẫu `.png`), `PipelineVisualizer` (bám sát slide), `scripts/run_eda.py` (`input_analysis.md` đủ 43 lớp + `sizes`/`coords` cả 3 tập); chạy pass 13/13 test nghiệm thu | `RANG_BUOC_DU_AN.md`, `worklog.md`, `src/data/dataset_inspector.py`, `src/visualization/pipeline_visualizer.py`, `scripts/run_eda.py`, `results/eda/pipeline_overview.png`, `results/eda/input_analysis.md`, `results/eda/class_distribution.csv`, `results/eda/eda_summary.json`, `results/eda/sample_images/class_00..42.png`, `tests/test_phase1_a.py` | Đã hoàn tất & kiểm thử pass; sẵn sàng bàn giao cho B làm **B1.1**, **B1.2**, **B1.3**. Lưu ý cài các gói còn thiếu trong `requirements.txt` khi có mạng. |
| | | | | | | |
| | | | | | | |

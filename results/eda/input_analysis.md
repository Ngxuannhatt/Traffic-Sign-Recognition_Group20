# Phân Tích Bài Toán & Đặc Điểm Ảnh Đầu Vào (Mục 1.1 & 2.1)

> Tài liệu được sinh tự động bởi `scripts/run_eda.py` từ dữ liệu thực tế trong `archive/`.  
> Bám sát **`YeuCau_DoAn_XuLyAnh.pdf`** và **Slide bài giảng Lecture 01 & 02 (ThS. Phù Khắc Anh, FIT, HCMUTE)**.

## 1. Mô tả bài toán & lý do chọn hướng giải pháp
- **Đề tài 27:** Nhận dạng tín hiệu giao thông (Traffic Sign Recognition).
- **Loại bài toán:** Phân loại ảnh đa lớp (Multi-class Image Classification) gồm **43 lớp** biển báo giao thông (`ClassId` từ `0` đến `42`).
- **Ứng dụng:** Thị giác máy tính trong hệ thống trợ lái nâng cao (ADAS) và xe tự hành (*High-level vision* theo **Lecture 01**).
- **Lý do chọn kết hợp 2 nhánh (Traditional DIP + Deep Learning CNN):**
  - *Nhánh truyền thống (HOG + HSV + SVM/RF):* Bám sát **Chương 6** và giúp làm mốc tham chiếu (baseline) nhẹ, giải thích trực quan đặc trưng biên/hình dạng & màu sắc.
  - *Nhánh học sâu (CNNBaseline & TrafficSignCNN trên PyTorch):* Tự động học đặc trưng phân cấp bất biến hơn trước điều kiện sáng/mờ/nhiễu ngoài trời, hướng đến độ chính xác **≥ 95%**.
- **Input – Output của hệ thống:**
  - *Đầu vào (Input):* Tensor ảnh chuẩn hóa **`32×32×3`** (RGB, nhánh màu) hoặc **`32×32×1`** (Grayscale, nhánh LHE/CLAHE); ngoài ra Demo hỗ trợ ảnh kích thước bất kỳ, video và camera.
  - *Đầu ra (Output):* Nhãn lớp dự đoán (`0`–`42`), tên biển báo, **Top-3 xác suất (Softmax score)**, tốc độ suy luận (`ms/ảnh`, `FPS`) và các ảnh trung gian từng bước tiền xử lý.
- **Sơ đồ pipeline tổng thể:** Xem [pipeline_overview.png](pipeline_overview.png).

## 2. Nguồn, định dạng & quy trình chuẩn bị bộ dữ liệu (GTSRB)
- **Nguồn dữ liệu:** **Kaggle** — bộ dữ liệu **German Traffic Sign Recognition Benchmark (GTSRB)** đã tiền xử lý và đóng gói sẵn trong thư mục `archive/`.
- **Định dạng ảnh:**
  - Ảnh gốc của GTSRB có định dạng **`.ppm`** (Portable Pixmap).
  - Bản tải từ Kaggle lưu trữ dưới dạng **`.pickle`** (mảng NumPy `uint8` kích thước `N×32×32×3`, tiện nạp nhanh cho huấn luyện).
  - **Minh chứng hình ảnh định dạng `.png`:** Đã trích xuất **`43` ảnh mẫu thật** (đủ 43 lớp) vào thư mục [sample_images/](sample_images/) kèm danh sách `manifest.json`.
- **Cấu trúc mỗi file `.pickle` gốc (`train.pickle`, `valid.pickle`, `test.pickle`):** Gồm 4 trường:
  - `features`: Mảng ảnh 4D `(N, 32, 32, 3)` kiểu `uint8`.
  - `labels`: Nhãn nguyên 1D `(N,)` giá trị từ `0` đến `42` (ánh xạ qua `archive/label_names.csv`).
  - `sizes`: Kích thước gốc `(width, height)` trước khi resize về `32×32`.
  - `coords`: Tọa độ hộp bao `(x1, y1, x2, y2)` quanh biển báo trong ảnh gốc.
- **Quy trình chuẩn bị các bộ tiền xử lý sẵn (`archive/datasets_preparing.py`):**
  - `data0.pickle`: RGB + Shuffling (mốc gốc chưa chuẩn hóa).
  - `data1.pickle`: RGB + Shuffling + chuẩn hóa `/255.0`.
  - `data2.pickle`: RGB + Shuffling + `/255.0` + trừ Mean (`mean_image_rgb.pickle`).
  - `data3.pickle`: RGB + Shuffling + `/255.0` + Mean + STD (`std_rgb.pickle`).
  - `data4.pickle`: Grayscale (`Y' = 0.299R + 0.587G + 0.114B`) + Shuffling.
  - `data5.pickle`: Grayscale + Shuffling + Local Histogram Equalization (LHE).
  - `data6.pickle`: Grayscale + Shuffling + LHE + `/255.0`.
  - `data7.pickle`: Grayscale + Shuffling + LHE + `/255.0` + Mean (`mean_image_gray.pickle`).
  - `data8.pickle`: Grayscale + Shuffling + LHE + `/255.0` + Mean + STD (`std_gray.pickle`).

## 3. Thống kê kỹ thuật & tỷ lệ chia tập dữ liệu

| Tập dữ liệu | Số lượng ảnh | Tỷ lệ (%) | Shape ảnh | Dtype / Độ sâu bit | Pixel Min–Max | Mean ± Std | Số lớp | Kích thước gốc W×H (min–max, median) | Hợp lệ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Train** (`train.pickle`) | 34,799 | 67.13% | `[32, 32, 3]` | `uint8` (8-bit, L=256) | 0 – 255 | 82.68 ± 67.85 | 43 | W: 25–243 (43), H: 25–225 (43) | Hợp lệ |
| **Valid** (`valid.pickle`) | 4,410 | 8.51% | `[32, 32, 3]` | `uint8` (8-bit, L=256) | 0 – 255 | 83.56 ± 69.89 | 43 | W: 25–218 (43), H: 25–201 (43) | Hợp lệ |
| **Test** (`test.pickle`) | 12,630 | 24.36% | `[32, 32, 3]` | `uint8` (8-bit, L=256) | 0 – 255 | 82.15 ± 68.74 | 43 | W: 2–253 (43), H: 25–232 (43) | Hợp lệ |
| **Tổng cộng** | **51,839** | **100.0%** | — | — | — | — | **43** | — | — |

## 4. Đặc điểm ảnh đầu vào (liên hệ Lecture 01 & Lecture 02)
- **Biểu diễn ảnh số (*Lecture 01*):** Mỗi ảnh là hàm cường độ rời rạc $f(x, y)$ gồm $32×32 = 1.024$ điểm ảnh (pixel).
- **Độ phân giải không gian (*Lecture 02*):** Ảnh gốc có độ phân giải không đồng đều (`25×25` đến hơn `240×225` px), được lấy mẫu lại (resize) về chuẩn **`M × N = 32 × 32`** để đồng bộ đầu vào mô hình.
- **Độ phân giải mức xám (*Lecture 02*):** **`k = 8`-bit** tương ứng **`L = 2^8 = 256`** mức cường độ nguyên `[0, 255]` cho mỗi kênh màu.
- **Kênh màu:** **RGB (3 kênh)** giữ đặc trưng màu sắc quan trọng (đỏ: biển cấm/nguy hiểm; xanh dương: biển hiệu lệnh; vàng/trắng: biển ưu tiên); **Grayscale (1 kênh)** giảm chiều tính toán và tăng hiệu quả cân bằng tương phản cục bộ (**CLAHE / LHE**, *Lecture 03*).
- **Điều kiện chụp thực tế ngoài trời:** Ảnh chụp từ camera xe đang di chuyển nên có hiện tượng ngược sáng, bóng râm, ban đêm, mờ chuyển động, nhiễu cảm biến và biến dạng góc nhìn nhẹ.
- **Mất cân bằng lớp (tập Train):** Lớp ít nhất là **`0 - Speed limit (20km/h)`** (180 ảnh), lớp nhiều nhất là **`2 - Speed limit (50km/h)`** (2010 ảnh) — tỷ lệ chênh lệch **`11.17×`**.
- **Lưu ý quan trọng khi Data Augmentation:** **Tuyệt đối KHÔNG dùng phép lật ngang/dọc (Flip)** vì làm đổi nghĩa nhãn biển báo có hướng (ví dụ: *rẽ trái* ↔ *rẽ phải*, *đi bên trái* ↔ *đi bên phải*, *đường cong trái* ↔ *phải*).

## 5. Bảng ý nghĩa đầy đủ 43 lớp biển báo GTSRB (0–42)

| ClassId | Tên tiếng Anh (`SignName`) | Ý nghĩa tiếng Việt | Nhóm biển báo | Train | Valid | Test | Tổng |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| 0 | Speed limit (20km/h) | Giới hạn tốc độ (20 km/h) | Giới hạn tốc độ | 180 | 30 | 60 | 270 |
| 1 | Speed limit (30km/h) | Giới hạn tốc độ (30 km/h) | Giới hạn tốc độ | 1,980 | 240 | 720 | 2,940 |
| 2 | Speed limit (50km/h) | Giới hạn tốc độ (50 km/h) | Giới hạn tốc độ | 2,010 | 240 | 750 | 3,000 |
| 3 | Speed limit (60km/h) | Giới hạn tốc độ (60 km/h) | Giới hạn tốc độ | 1,260 | 150 | 450 | 1,860 |
| 4 | Speed limit (70km/h) | Giới hạn tốc độ (70 km/h) | Giới hạn tốc độ | 1,770 | 210 | 660 | 2,640 |
| 5 | Speed limit (80km/h) | Giới hạn tốc độ (80 km/h) | Giới hạn tốc độ | 1,650 | 210 | 630 | 2,490 |
| 6 | End of speed limit (80km/h) | Hết giới hạn tốc độ (80 km/h) | Hết lệnh cấm | 360 | 60 | 150 | 570 |
| 7 | Speed limit (100km/h) | Giới hạn tốc độ (100 km/h) | Giới hạn tốc độ | 1,290 | 150 | 450 | 1,890 |
| 8 | Speed limit (120km/h) | Giới hạn tốc độ (120 km/h) | Giới hạn tốc độ | 1,260 | 150 | 450 | 1,860 |
| 9 | No passing | Cấm vượt | Biển báo cấm | 1,320 | 150 | 480 | 1,950 |
| 10 | No passing for vehicles over 3.5 metric tons | Cấm xe trên 3,5 tấn vượt | Biển báo cấm | 1,800 | 210 | 660 | 2,670 |
| 11 | Right-of-way at the next intersection | Giao nhau được ưu tiên ở ngã rẽ kế tiếp | Cảnh báo nguy hiểm | 1,170 | 150 | 420 | 1,740 |
| 12 | Priority road | Đường ưu tiên | Biển ưu tiên | 1,890 | 210 | 690 | 2,790 |
| 13 | Yield | Nhường đường | Biển ưu tiên | 1,920 | 240 | 720 | 2,880 |
| 14 | Stop | Dừng lại (STOP) | Biển ưu tiên | 690 | 90 | 270 | 1,050 |
| 15 | No vehicles | Cấm các phương tiện | Biển báo cấm | 540 | 90 | 210 | 840 |
| 16 | Vehicles over 3.5 metric tons prohibited | Cấm xe trên 3,5 tấn | Biển báo cấm | 360 | 60 | 150 | 570 |
| 17 | No entry | Cấm đi ngược chiều | Biển báo cấm | 990 | 120 | 360 | 1,470 |
| 18 | General caution | Chú ý nguy hiểm chung | Cảnh báo nguy hiểm | 1,080 | 120 | 390 | 1,590 |
| 19 | Dangerous curve to the left | Đường cong nguy hiểm bên trái | Cảnh báo nguy hiểm | 180 | 30 | 60 | 270 |
| 20 | Dangerous curve to the right | Đường cong nguy hiểm bên phải | Cảnh báo nguy hiểm | 300 | 60 | 90 | 450 |
| 21 | Double curve | Đường cong kép nguy hiểm | Cảnh báo nguy hiểm | 270 | 60 | 90 | 420 |
| 22 | Bumpy road | Đường gồ ghề / mấp mô | Cảnh báo nguy hiểm | 330 | 60 | 120 | 510 |
| 23 | Slippery road | Đường trơn trượt | Cảnh báo nguy hiểm | 450 | 60 | 150 | 660 |
| 24 | Road narrows on the right | Đường bị thu hẹp bên phải | Cảnh báo nguy hiểm | 240 | 30 | 90 | 360 |
| 25 | Road work | Công trường đang thi công | Cảnh báo nguy hiểm | 1,350 | 150 | 480 | 1,980 |
| 26 | Traffic signals | Đèn tín hiệu giao thông | Cảnh báo nguy hiểm | 540 | 60 | 180 | 780 |
| 27 | Pedestrians | Người đi bộ cắt ngang | Cảnh báo nguy hiểm | 210 | 30 | 60 | 300 |
| 28 | Children crossing | Trẻ em qua đường | Cảnh báo nguy hiểm | 480 | 60 | 150 | 690 |
| 29 | Bicycles crossing | Xe đạp cắt ngang | Cảnh báo nguy hiểm | 240 | 30 | 90 | 360 |
| 30 | Beware of ice/snow | Cảnh báo băng/tuyết trơn | Cảnh báo nguy hiểm | 390 | 60 | 150 | 600 |
| 31 | Wild animals crossing | Động vật hoang dã qua đường | Cảnh báo nguy hiểm | 690 | 90 | 270 | 1,050 |
| 32 | End of all speed and passing limits | Hết mọi lệnh giới hạn tốc độ & cấm vượt | Hết lệnh cấm | 210 | 30 | 60 | 300 |
| 33 | Turn right ahead | Bắt buộc rẽ phải phía trước | Biển hiệu lệnh | 599 | 90 | 210 | 899 |
| 34 | Turn left ahead | Bắt buộc rẽ trái phía trước | Biển hiệu lệnh | 360 | 60 | 120 | 540 |
| 35 | Ahead only | Chỉ được đi thẳng | Biển hiệu lệnh | 1,080 | 120 | 390 | 1,590 |
| 36 | Go straight or right | Đi thẳng hoặc rẽ phải | Biển hiệu lệnh | 330 | 60 | 120 | 510 |
| 37 | Go straight or left | Đi thẳng hoặc rẽ trái | Biển hiệu lệnh | 180 | 30 | 60 | 270 |
| 38 | Keep right | Đi về phía bên phải | Biển hiệu lệnh | 1,860 | 210 | 690 | 2,760 |
| 39 | Keep left | Đi về phía bên trái | Biển hiệu lệnh | 270 | 30 | 90 | 390 |
| 40 | Roundabout mandatory | Bùng binh / vòng xuyến bắt buộc | Biển hiệu lệnh | 300 | 60 | 90 | 450 |
| 41 | End of no passing | Hết lệnh cấm vượt | Hết lệnh cấm | 210 | 30 | 60 | 300 |
| 42 | End of no passing by vehicles over 3.5 metric tons | Hết lệnh cấm xe trên 3,5 tấn vượt | Hết lệnh cấm | 210 | 30 | 90 | 330 |

## 6. Kết quả kiểm tra tính toàn vẹn dữ liệu
- **train:** `image_nan=0`, `image_inf=0`, `label_nan=0`, `out_of_range_labels=0`, `missing_classes=[]`.
- **valid:** `image_nan=0`, `image_inf=0`, `label_nan=0`, `out_of_range_labels=0`, `missing_classes=[]`.
- **test:** `image_nan=0`, `image_inf=0`, `label_nan=0`, `out_of_range_labels=0`, `missing_classes=[]`.

## 7. Minh chứng hình ảnh & tệp xuất ra
- Sơ đồ pipeline tổng thể: [pipeline_overview.png](pipeline_overview.png)
- Bảng phân bố 43 lớp (CSV): [class_distribution.csv](class_distribution.csv)
- Tóm tắt kỹ thuật (JSON): [eda_summary.json](eda_summary.json)
- Ảnh mẫu thật định dạng `.png` (`43` lớp): [sample_images/](sample_images/) (ví dụ: [class_14.png — STOP](sample_images/class_14.png), [class_17.png — Cấm đi ngược chiều](sample_images/class_17.png), [class_02.png — Giới hạn 50 km/h](sample_images/class_02.png)).

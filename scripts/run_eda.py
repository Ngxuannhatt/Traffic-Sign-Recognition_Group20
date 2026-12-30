"""Script chạy toàn bộ bước Khám phá dữ liệu Phần A — Phase 1 (A1.1, A1.2, A1.3).

Bám sát YeuCau_DoAn_XuLyAnh.pdf (Yêu cầu 1 & 2) và Slide Lecture 01 & 02 (ThS. Phù Khắc Anh, HCMUTE).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

# Đảm bảo import được package nội bộ khi chạy trực tiếp từ thư mục gốc
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from configs.config import ProjectConfig
from src.data.dataset_inspector import DatasetInspector
from src.data.dataset_loader import DatasetLoader
from src.visualization.pipeline_visualizer import PipelineVisualizer


def generate_input_analysis_md(
    output_path: Path,
    summaries: dict[str, dict],
    validations: dict[str, dict],
    ratios: dict[str, float],
    rows: list[dict],
    sample_manifest: list[dict],
) -> None:
    """Sinh tài liệu phân tích bài toán, đặc điểm ảnh đầu vào và bảng đủ 43 lớp (Mục 1.1 & Mục 2.1)."""
    output_path.parent.mkdir(parents=True, exist_ok=True)

    train_sorted = sorted(rows, key=lambda r: r["TrainCount"])
    min_cls = train_sorted[0]
    max_cls = train_sorted[-1]
    imbalance_ratio = round(max_cls["TrainCount"] / max(min_cls["TrainCount"], 1), 2)

    tr = summaries["train"]
    va = summaries["valid"]
    te = summaries["test"]

    lines = [
        "# Phân Tích Bài Toán & Đặc Điểm Ảnh Đầu Vào (Mục 1.1 & 2.1)",
        "",
        "> Tài liệu được sinh tự động bởi `scripts/run_eda.py` từ dữ liệu thực tế trong `archive/`.  ",
        "> Bám sát **`YeuCau_DoAn_XuLyAnh.pdf`** và **Slide bài giảng Lecture 01 & 02 (ThS. Phù Khắc Anh, FIT, HCMUTE)**.",
        "",
        "## 1. Mô tả bài toán & lý do chọn hướng giải pháp",
        "- **Đề tài 27:** Nhận dạng tín hiệu giao thông (Traffic Sign Recognition).",
        "- **Loại bài toán:** Phân loại ảnh đa lớp (Multi-class Image Classification) gồm **43 lớp** biển báo giao thông (`ClassId` từ `0` đến `42`).",
        "- **Ứng dụng:** Thị giác máy tính trong hệ thống trợ lái nâng cao (ADAS) và xe tự hành (*High-level vision* theo **Lecture 01**).",
        "- **Lý do chọn kết hợp 2 nhánh (Traditional DIP + Deep Learning CNN):**",
        "  - *Nhánh truyền thống (HOG + HSV + SVM/RF):* Bám sát **Chương 6** và giúp làm mốc tham chiếu (baseline) nhẹ, giải thích trực quan đặc trưng biên/hình dạng & màu sắc.",
        "  - *Nhánh học sâu (CNNBaseline & TrafficSignCNN trên PyTorch):* Tự động học đặc trưng phân cấp bất biến hơn trước điều kiện sáng/mờ/nhiễu ngoài trời, hướng đến độ chính xác **≥ 95%**.",
        "- **Input – Output của hệ thống:**",
        "  - *Đầu vào (Input):* Tensor ảnh chuẩn hóa **`32×32×3`** (RGB, nhánh màu) hoặc **`32×32×1`** (Grayscale, nhánh LHE/CLAHE); ngoài ra Demo hỗ trợ ảnh kích thước bất kỳ, video và camera.",
        "  - *Đầu ra (Output):* Nhãn lớp dự đoán (`0`–`42`), tên biển báo, **Top-3 xác suất (Softmax score)**, tốc độ suy luận (`ms/ảnh`, `FPS`) và các ảnh trung gian từng bước tiền xử lý.",
        "- **Sơ đồ pipeline tổng thể:** Xem [pipeline_overview.png](pipeline_overview.png).",
        "",
        "## 2. Nguồn, định dạng & quy trình chuẩn bị bộ dữ liệu (GTSRB)",
        "- **Nguồn dữ liệu:** **Kaggle** — bộ dữ liệu **German Traffic Sign Recognition Benchmark (GTSRB)** đã tiền xử lý và đóng gói sẵn trong thư mục `archive/`.",
        "- **Định dạng ảnh:**",
        "  - Ảnh gốc của GTSRB có định dạng **`.ppm`** (Portable Pixmap).",
        "  - Bản tải từ Kaggle lưu trữ dưới dạng **`.pickle`** (mảng NumPy `uint8` kích thước `N×32×32×3`, tiện nạp nhanh cho huấn luyện).",
        f"  - **Minh chứng hình ảnh định dạng `.png`:** Đã trích xuất **`{len(sample_manifest)}` ảnh mẫu thật** (đủ 43 lớp) vào thư mục [sample_images/](sample_images/) kèm danh sách `manifest.json`.",
        "- **Cấu trúc mỗi file `.pickle` gốc (`train.pickle`, `valid.pickle`, `test.pickle`):** Gồm 4 trường:",
        "  - `features`: Mảng ảnh 4D `(N, 32, 32, 3)` kiểu `uint8`.",
        "  - `labels`: Nhãn nguyên 1D `(N,)` giá trị từ `0` đến `42` (ánh xạ qua `archive/label_names.csv`).",
        "  - `sizes`: Kích thước gốc `(width, height)` trước khi resize về `32×32`.",
        "  - `coords`: Tọa độ hộp bao `(x1, y1, x2, y2)` quanh biển báo trong ảnh gốc.",
        "- **Quy trình chuẩn bị các bộ tiền xử lý sẵn (`archive/datasets_preparing.py`):**",
        "  - `data0.pickle`: RGB + Shuffling (mốc gốc chưa chuẩn hóa).",
        "  - `data1.pickle`: RGB + Shuffling + chuẩn hóa `/255.0`.",
        "  - `data2.pickle`: RGB + Shuffling + `/255.0` + trừ Mean (`mean_image_rgb.pickle`).",
        "  - `data3.pickle`: RGB + Shuffling + `/255.0` + Mean + STD (`std_rgb.pickle`).",
        "  - `data4.pickle`: Grayscale (`Y' = 0.299R + 0.587G + 0.114B`) + Shuffling.",
        "  - `data5.pickle`: Grayscale + Shuffling + Local Histogram Equalization (LHE).",
        "  - `data6.pickle`: Grayscale + Shuffling + LHE + `/255.0`.",
        "  - `data7.pickle`: Grayscale + Shuffling + LHE + `/255.0` + Mean (`mean_image_gray.pickle`).",
        "  - `data8.pickle`: Grayscale + Shuffling + LHE + `/255.0` + Mean + STD (`std_gray.pickle`).",
        "",
        "## 3. Thống kê kỹ thuật & tỷ lệ chia tập dữ liệu",
        "",
        "| Tập dữ liệu | Số lượng ảnh | Tỷ lệ (%) | Shape ảnh | Dtype / Độ sâu bit | Pixel Min–Max | Mean ± Std | Số lớp | Kích thước gốc W×H (min–max, median) | Hợp lệ |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
        f"| **Train** (`train.pickle`) | {tr['num_samples']:,} | {ratios['train_pct']}% | `{tr['image_shape']}` | `{tr['image_dtype']}` ({tr['bit_depth']}-bit, L={tr['intensity_levels']}) | {tr['pixel_min']:.0f} – {tr['pixel_max']:.0f} | {tr['pixel_mean']:.2f} ± {tr['pixel_std']:.2f} | {tr['num_unique_classes']} | W: {tr['original_width_min']}–{tr['original_width_max']} ({tr['original_width_median']:.0f}), H: {tr['original_height_min']}–{tr['original_height_max']} ({tr['original_height_median']:.0f}) | {'Hợp lệ' if validations['train']['is_valid'] else 'Cảnh báo'} |",
        f"| **Valid** (`valid.pickle`) | {va['num_samples']:,} | {ratios['valid_pct']}% | `{va['image_shape']}` | `{va['image_dtype']}` ({va['bit_depth']}-bit, L={va['intensity_levels']}) | {va['pixel_min']:.0f} – {va['pixel_max']:.0f} | {va['pixel_mean']:.2f} ± {va['pixel_std']:.2f} | {va['num_unique_classes']} | W: {va['original_width_min']}–{va['original_width_max']} ({va['original_width_median']:.0f}), H: {va['original_height_min']}–{va['original_height_max']} ({va['original_height_median']:.0f}) | {'Hợp lệ' if validations['valid']['is_valid'] else 'Cảnh báo'} |",
        f"| **Test** (`test.pickle`) | {te['num_samples']:,} | {ratios['test_pct']}% | `{te['image_shape']}` | `{te['image_dtype']}` ({te['bit_depth']}-bit, L={te['intensity_levels']}) | {te['pixel_min']:.0f} – {te['pixel_max']:.0f} | {te['pixel_mean']:.2f} ± {te['pixel_std']:.2f} | {te['num_unique_classes']} | W: {te['original_width_min']}–{te['original_width_max']} ({te['original_width_median']:.0f}), H: {te['original_height_min']}–{te['original_height_max']} ({te['original_height_median']:.0f}) | {'Hợp lệ' if validations['test']['is_valid'] else 'Cảnh báo'} |",
        f"| **Tổng cộng** | **{ratios['total']:,}** | **100.0%** | — | — | — | — | **43** | — | — |",
        "",
        "## 4. Đặc điểm ảnh đầu vào (liên hệ Lecture 01 & Lecture 02)",
        "- **Biểu diễn ảnh số (*Lecture 01*):** Mỗi ảnh là hàm cường độ rời rạc $f(x, y)$ gồm $32×32 = 1.024$ điểm ảnh (pixel).",
        "- **Độ phân giải không gian (*Lecture 02*):** Ảnh gốc có độ phân giải không đồng đều (`25×25` đến hơn `240×225` px), được lấy mẫu lại (resize) về chuẩn **`M × N = 32 × 32`** để đồng bộ đầu vào mô hình.",
        "- **Độ phân giải mức xám (*Lecture 02*):** **`k = 8`-bit** tương ứng **`L = 2^8 = 256`** mức cường độ nguyên `[0, 255]` cho mỗi kênh màu.",
        "- **Kênh màu:** **RGB (3 kênh)** giữ đặc trưng màu sắc quan trọng (đỏ: biển cấm/nguy hiểm; xanh dương: biển hiệu lệnh; vàng/trắng: biển ưu tiên); **Grayscale (1 kênh)** giảm chiều tính toán và tăng hiệu quả cân bằng tương phản cục bộ (**CLAHE / LHE**, *Lecture 03*).",
        "- **Điều kiện chụp thực tế ngoài trời:** Ảnh chụp từ camera xe đang di chuyển nên có hiện tượng ngược sáng, bóng râm, ban đêm, mờ chuyển động, nhiễu cảm biến và biến dạng góc nhìn nhẹ.",
        f"- **Mất cân bằng lớp (tập Train):** Lớp ít nhất là **`{min_cls['ClassId']} - {min_cls['SignName']}`** ({min_cls['TrainCount']} ảnh), lớp nhiều nhất là **`{max_cls['ClassId']} - {max_cls['SignName']}`** ({max_cls['TrainCount']} ảnh) — tỷ lệ chênh lệch **`{imbalance_ratio}×`**.",
        "- **Lưu ý quan trọng khi Data Augmentation:** **Tuyệt đối KHÔNG dùng phép lật ngang/dọc (Flip)** vì làm đổi nghĩa nhãn biển báo có hướng (ví dụ: *rẽ trái* ↔ *rẽ phải*, *đi bên trái* ↔ *đi bên phải*, *đường cong trái* ↔ *phải*).",
        "",
        "## 5. Bảng ý nghĩa đầy đủ 43 lớp biển báo GTSRB (0–42)",
        "",
        "| ClassId | Tên tiếng Anh (`SignName`) | Ý nghĩa tiếng Việt | Nhóm biển báo | Train | Valid | Test | Tổng |",
        "| :---: | :--- | :--- | :--- | :---: | :---: | :---: | :---: |",
    ]

    for r in rows:
        lines.append(
            f"| {r['ClassId']} | {r['SignName']} | {r['SignNameVi']} | {r['Group']} "
            f"| {r['TrainCount']:,} | {r['ValidCount']:,} | {r['TestCount']:,} | {r['TotalCount']:,} |"
        )

    lines.extend(
        [
            "",
            "## 6. Kết quả kiểm tra tính toàn vẹn dữ liệu",
        ]
    )
    for split in ("train", "valid", "test"):
        v = validations[split]
        lines.append(
            f"- **{split}:** `image_nan={v['image_nan_count']}`, `image_inf={v['image_inf_count']}`, "
            f"`label_nan={v['label_nan_count']}`, `out_of_range_labels={v['out_of_range_labels']}`, "
            f"`missing_classes={v['missing_classes']}`."
        )

    lines.extend(
        [
            "",
            "## 7. Minh chứng hình ảnh & tệp xuất ra",
            "- Sơ đồ pipeline tổng thể: [pipeline_overview.png](pipeline_overview.png)",
            "- Bảng phân bố 43 lớp (CSV): [class_distribution.csv](class_distribution.csv)",
            "- Tóm tắt kỹ thuật (JSON): [eda_summary.json](eda_summary.json)",
            f"- Ảnh mẫu thật định dạng `.png` (`{len(sample_manifest)}` lớp): [sample_images/](sample_images/) (ví dụ: [class_14.png — STOP](sample_images/class_14.png), [class_17.png — Cấm đi ngược chiều](sample_images/class_17.png), [class_02.png — Giới hạn 50 km/h](sample_images/class_02.png)).",
            "",
        ]
    )

    output_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    """Thực thi kiểm tra kỹ thuật dữ liệu, xuất CSV/JSON, ảnh mẫu PNG, sơ đồ pipeline và tài liệu phân tích."""
    config = ProjectConfig()
    eda_dir = config.results_dir / "eda"
    eda_dir.mkdir(parents=True, exist_ok=True)

    loader = DatasetLoader(config.data_dir)
    inspector = DatasetInspector()
    pipeline_viz = PipelineVisualizer()

    print("[1/6] Đang nạp nhãn và dữ liệu train/valid/test từ archive/...")
    label_names = loader.load_label_names(config.label_names_path.name)
    train_data = loader.load_split("train")
    valid_data = loader.load_split("valid")
    test_data = loader.load_split("test")

    splits = {
        "train": train_data,
        "valid": valid_data,
        "test": test_data,
    }

    print("[2/6] Đang kiểm tra kỹ thuật (shape, dtype, bit-depth, min/max, sizes, coords, NaN/Inf)...")
    summaries: dict[str, dict] = {}
    validations: dict[str, dict] = {}
    for split_name, payload in splits.items():
        summaries[split_name] = inspector.summarize_split(
            payload["features"],
            payload["labels"],
            split_name=split_name,
            sizes=payload.get("sizes"),
            coords=payload.get("coords"),
        )
        validations[split_name] = inspector.check_invalid_values(
            payload["features"],
            payload["labels"],
            num_classes=len(label_names),
        )

    ratios = inspector.compute_split_ratios(
        summaries["train"]["num_samples"],
        summaries["valid"]["num_samples"],
        summaries["test"]["num_samples"],
    )

    print("[3/6] Đang xuất results/eda/class_distribution.csv và eda_summary.json...")
    csv_path = eda_dir / "class_distribution.csv"
    rows = inspector.export_class_distribution(
        train_data["labels"],
        valid_data["labels"],
        test_data["labels"],
        label_names=label_names,
        output_path=csv_path,
    )

    print("[4/6] Đang xuất 43 ảnh mẫu thật định dạng .png vào results/eda/sample_images/...")
    samples_dir = eda_dir / "sample_images"
    sample_manifest = inspector.export_sample_images(
        train_data["features"],
        train_data["labels"],
        label_names=label_names,
        output_dir=samples_dir,
    )

    summary_payload = {
        "dataset": "GTSRB (Kaggle preprocessed pickle; gốc ảnh .ppm)",
        "num_classes": len(label_names),
        "exported_sample_pngs": len(sample_manifest),
        "split_ratios": ratios,
        "summaries": summaries,
        "validations": validations,
    }
    json_path = eda_dir / "eda_summary.json"
    json_path.write_text(json.dumps(summary_payload, indent=2, ensure_ascii=False), encoding="utf-8")

    print("[5/6] Đang vẽ sơ đồ pipeline tổng thể results/eda/pipeline_overview.png...")
    pipeline_path = eda_dir / "pipeline_overview.png"
    pipeline_viz.plot_pipeline_overview(
        output_path=pipeline_path,
        total_samples=int(ratios["total"]),
        num_classes=len(label_names),
        image_size=config.image_size,
    )

    print("[6/6] Đang xuất tài liệu phân tích results/eda/input_analysis.md...")
    analysis_path = eda_dir / "input_analysis.md"
    generate_input_analysis_md(
        output_path=analysis_path,
        summaries=summaries,
        validations=validations,
        ratios=ratios,
        rows=rows,
        sample_manifest=sample_manifest,
    )

    print("\n=== TÓM TẮT KẾT QUẢ PHASE 1 — PHẦN A (ĐÃ ĐỐI CHIẾU PDF & SLIDE) ===")
    for split_name in ("train", "valid", "test"):
        s = summaries[split_name]
        v = validations[split_name]
        print(
            f"  {split_name.upper():5s}: {s['num_samples']:6,} ảnh | shape={s['image_shape']} "
            f"| dtype={s['image_dtype']} ({s['bit_depth']}-bit) | range=[{s['pixel_min']:.0f}, {s['pixel_max']:.0f}] "
            f"| classes={s['num_unique_classes']} | valid={v['is_valid']}"
        )
    print(f"  Tỷ lệ chia: Train {ratios['train_pct']}% / Valid {ratios['valid_pct']}% / Test {ratios['test_pct']}% (Tổng: {ratios['total']:,})")
    print(f"  Ảnh mẫu PNG đã xuất: {len(sample_manifest)} ảnh tại {samples_dir}")
    print(f"  Đã tạo: {csv_path}")
    print(f"  Đã tạo: {json_path}")
    print(f"  Đã tạo: {pipeline_path}")
    print(f"  Đã tạo: {analysis_path}")


if __name__ == "__main__":
    main()

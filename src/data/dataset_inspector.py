"""Kiểm tra kỹ thuật và thống kê phân bố dữ liệu GTSRB (Mục 2.1 — Thành viên A).

Bám sát YeuCau_DoAn_XuLyAnh.pdf (Yêu cầu 1) và Slide Lecture 02 (độ phân giải không gian, mức xám 8-bit).
"""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image


# Ánh xạ ý nghĩa tiếng Việt & nhóm biển báo cho đủ 43 lớp GTSRB (0..42)
GTSRB_CLASS_METADATA: dict[int, tuple[str, str]] = {
    0: ("Giới hạn tốc độ (20 km/h)", "Giới hạn tốc độ"),
    1: ("Giới hạn tốc độ (30 km/h)", "Giới hạn tốc độ"),
    2: ("Giới hạn tốc độ (50 km/h)", "Giới hạn tốc độ"),
    3: ("Giới hạn tốc độ (60 km/h)", "Giới hạn tốc độ"),
    4: ("Giới hạn tốc độ (70 km/h)", "Giới hạn tốc độ"),
    5: ("Giới hạn tốc độ (80 km/h)", "Giới hạn tốc độ"),
    6: ("Hết giới hạn tốc độ (80 km/h)", "Hết lệnh cấm"),
    7: ("Giới hạn tốc độ (100 km/h)", "Giới hạn tốc độ"),
    8: ("Giới hạn tốc độ (120 km/h)", "Giới hạn tốc độ"),
    9: ("Cấm vượt", "Biển báo cấm"),
    10: ("Cấm xe trên 3,5 tấn vượt", "Biển báo cấm"),
    11: ("Giao nhau được ưu tiên ở ngã rẽ kế tiếp", "Cảnh báo nguy hiểm"),
    12: ("Đường ưu tiên", "Biển ưu tiên"),
    13: ("Nhường đường", "Biển ưu tiên"),
    14: ("Dừng lại (STOP)", "Biển ưu tiên"),
    15: ("Cấm các phương tiện", "Biển báo cấm"),
    16: ("Cấm xe trên 3,5 tấn", "Biển báo cấm"),
    17: ("Cấm đi ngược chiều", "Biển báo cấm"),
    18: ("Chú ý nguy hiểm chung", "Cảnh báo nguy hiểm"),
    19: ("Đường cong nguy hiểm bên trái", "Cảnh báo nguy hiểm"),
    20: ("Đường cong nguy hiểm bên phải", "Cảnh báo nguy hiểm"),
    21: ("Đường cong kép nguy hiểm", "Cảnh báo nguy hiểm"),
    22: ("Đường gồ ghề / mấp mô", "Cảnh báo nguy hiểm"),
    23: ("Đường trơn trượt", "Cảnh báo nguy hiểm"),
    24: ("Đường bị thu hẹp bên phải", "Cảnh báo nguy hiểm"),
    25: ("Công trường đang thi công", "Cảnh báo nguy hiểm"),
    26: ("Đèn tín hiệu giao thông", "Cảnh báo nguy hiểm"),
    27: ("Người đi bộ cắt ngang", "Cảnh báo nguy hiểm"),
    28: ("Trẻ em qua đường", "Cảnh báo nguy hiểm"),
    29: ("Xe đạp cắt ngang", "Cảnh báo nguy hiểm"),
    30: ("Cảnh báo băng/tuyết trơn", "Cảnh báo nguy hiểm"),
    31: ("Động vật hoang dã qua đường", "Cảnh báo nguy hiểm"),
    32: ("Hết mọi lệnh giới hạn tốc độ & cấm vượt", "Hết lệnh cấm"),
    33: ("Bắt buộc rẽ phải phía trước", "Biển hiệu lệnh"),
    34: ("Bắt buộc rẽ trái phía trước", "Biển hiệu lệnh"),
    35: ("Chỉ được đi thẳng", "Biển hiệu lệnh"),
    36: ("Đi thẳng hoặc rẽ phải", "Biển hiệu lệnh"),
    37: ("Đi thẳng hoặc rẽ trái", "Biển hiệu lệnh"),
    38: ("Đi về phía bên phải", "Biển hiệu lệnh"),
    39: ("Đi về phía bên trái", "Biển hiệu lệnh"),
    40: ("Bùng binh / vòng xuyến bắt buộc", "Biển hiệu lệnh"),
    41: ("Hết lệnh cấm vượt", "Hết lệnh cấm"),
    42: ("Hết lệnh cấm xe trên 3,5 tấn vượt", "Hết lệnh cấm"),
}


class DatasetInspector:
    """Kiểm tra shape, dtype, pixel min/max, NaN/Inf, sizes/coords và xuất thống kê/ảnh mẫu 43 lớp."""

    def summarize_split(
        self,
        images: np.ndarray,
        labels: np.ndarray,
        split_name: str,
        sizes: np.ndarray | None = None,
        coords: np.ndarray | None = None,
    ) -> dict[str, Any]:
        """Trả về thông tin thống kê kỹ thuật của một tập dữ liệu."""
        images_arr = np.asarray(images)
        labels_arr = np.asarray(labels)

        if images_arr.shape[0] != labels_arr.shape[0]:
            raise ValueError(
                f"Số lượng ảnh ({images_arr.shape[0]}) không khớp số lượng nhãn ({labels_arr.shape[0]}) ở tập {split_name}."
            )

        unique_labels = np.unique(labels_arr)
        bit_depth = images_arr.dtype.itemsize * 8
        summary: dict[str, Any] = {
            "split": split_name,
            "num_samples": int(images_arr.shape[0]),
            "image_shape": [int(dim) for dim in images_arr.shape[1:]],
            "tensor_shape": [int(dim) for dim in images_arr.shape],
            "image_dtype": str(images_arr.dtype),
            "label_dtype": str(labels_arr.dtype),
            "bit_depth": int(bit_depth),
            "intensity_levels": int(2 ** bit_depth) if np.issubdtype(images_arr.dtype, np.unsignedinteger) else None,
            "pixel_min": float(np.min(images_arr)),
            "pixel_max": float(np.max(images_arr)),
            "pixel_mean": round(float(np.mean(images_arr)), 4),
            "pixel_std": round(float(np.std(images_arr)), 4),
            "num_unique_classes": int(unique_labels.size),
            "label_min": int(np.min(unique_labels)),
            "label_max": int(np.max(unique_labels)),
        }

        if sizes is not None:
            sizes_arr = np.asarray(sizes)
            if sizes_arr.ndim == 2 and sizes_arr.shape[1] == 2:
                summary["original_width_min"] = int(np.min(sizes_arr[:, 0]))
                summary["original_width_max"] = int(np.max(sizes_arr[:, 0]))
                summary["original_width_median"] = float(np.median(sizes_arr[:, 0]))
                summary["original_height_min"] = int(np.min(sizes_arr[:, 1]))
                summary["original_height_max"] = int(np.max(sizes_arr[:, 1]))
                summary["original_height_median"] = float(np.median(sizes_arr[:, 1]))

        if coords is not None:
            coords_arr = np.asarray(coords)
            if coords_arr.ndim == 2 and coords_arr.shape[1] == 4:
                widths = coords_arr[:, 2] - coords_arr[:, 0]
                heights = coords_arr[:, 3] - coords_arr[:, 1]
                summary["bbox_width_min"] = int(np.min(widths))
                summary["bbox_width_max"] = int(np.max(widths))
                summary["bbox_height_min"] = int(np.min(heights))
                summary["bbox_height_max"] = int(np.max(heights))

        return summary

    def check_invalid_values(
        self,
        images: np.ndarray,
        labels: np.ndarray,
        num_classes: int = 43,
    ) -> dict[str, Any]:
        """Kiểm tra giá trị NaN/Inf trong ảnh/nhãn và nhãn nằm ngoài khoảng [0, num_classes - 1]."""
        images_arr = np.asarray(images)
        labels_arr = np.asarray(labels)

        image_nan_count = int(np.isnan(images_arr).sum()) if np.issubdtype(images_arr.dtype, np.floating) else 0
        image_inf_count = int(np.isinf(images_arr).sum()) if np.issubdtype(images_arr.dtype, np.floating) else 0
        label_nan_count = int(np.isnan(labels_arr).sum()) if np.issubdtype(labels_arr.dtype, np.floating) else 0
        label_inf_count = int(np.isinf(labels_arr).sum()) if np.issubdtype(labels_arr.dtype, np.floating) else 0

        if label_nan_count > 0 or label_inf_count > 0:
            out_of_range_count = -1
        else:
            out_of_range_count = int(np.sum((labels_arr < 0) | (labels_arr >= num_classes)))

        present_classes = set(int(c) for c in np.unique(labels_arr) if np.isfinite(c))
        missing_classes = sorted(set(range(num_classes)) - present_classes)

        is_valid = (
            image_nan_count == 0
            and image_inf_count == 0
            and label_nan_count == 0
            and label_inf_count == 0
            and out_of_range_count == 0
            and len(missing_classes) == 0
        )

        return {
            "is_valid": is_valid,
            "image_nan_count": image_nan_count,
            "image_inf_count": image_inf_count,
            "label_nan_count": label_nan_count,
            "label_inf_count": label_inf_count,
            "out_of_range_labels": out_of_range_count,
            "missing_classes": missing_classes,
        }

    def count_classes(self, labels: np.ndarray, num_classes: int = 43) -> dict[int, int]:
        """Đếm số lượng ảnh cho từng lớp từ 0 đến num_classes - 1."""
        labels_arr = np.asarray(labels, dtype=np.int64)
        counts = np.bincount(labels_arr, minlength=num_classes)
        return {class_id: int(counts[class_id]) for class_id in range(num_classes)}

    def compute_split_ratios(self, train_count: int, valid_count: int, test_count: int) -> dict[str, float]:
        """Tính tỷ lệ phần trăm chia tập train / valid / test."""
        total = train_count + valid_count + test_count
        if total <= 0:
            raise ValueError("Tổng số mẫu phải lớn hơn 0.")
        return {
            "total": total,
            "train_pct": round(train_count / total * 100.0, 2),
            "valid_pct": round(valid_count / total * 100.0, 2),
            "test_pct": round(test_count / total * 100.0, 2),
        }

    def export_class_distribution(
        self,
        train_y: np.ndarray,
        valid_y: np.ndarray,
        test_y: np.ndarray,
        label_names: list[str],
        output_path: str | Path,
        class_metadata: dict[int, tuple[str, str]] | None = None,
    ) -> list[dict[str, Any]]:
        """Xuất bảng thống kê phân bố 43 lớp kèm ý nghĩa tiếng Việt và nhóm biển báo ra file CSV."""
        num_classes = len(label_names)
        metadata = class_metadata if class_metadata is not None else GTSRB_CLASS_METADATA
        train_counts = self.count_classes(train_y, num_classes)
        valid_counts = self.count_classes(valid_y, num_classes)
        test_counts = self.count_classes(test_y, num_classes)

        train_total = max(sum(train_counts.values()), 1)
        valid_total = max(sum(valid_counts.values()), 1)
        test_total = max(sum(test_counts.values()), 1)
        grand_total = max(sum(train_counts.values()) + sum(valid_counts.values()) + sum(test_counts.values()), 1)

        rows: list[dict[str, Any]] = []
        for class_id in range(num_classes):
            tr_c = train_counts[class_id]
            va_c = valid_counts[class_id]
            te_c = test_counts[class_id]
            tot_c = tr_c + va_c + te_c
            vi_name, group_name = metadata.get(class_id, (label_names[class_id], "Khác"))
            rows.append(
                {
                    "ClassId": class_id,
                    "SignName": label_names[class_id],
                    "SignNameVi": vi_name,
                    "Group": group_name,
                    "TrainCount": tr_c,
                    "TrainPct": round(tr_c / train_total * 100.0, 4),
                    "ValidCount": va_c,
                    "ValidPct": round(va_c / valid_total * 100.0, 4),
                    "TestCount": te_c,
                    "TestPct": round(te_c / test_total * 100.0, 4),
                    "TotalCount": tot_c,
                    "TotalPct": round(tot_c / grand_total * 100.0, 4),
                }
            )

        out_path = Path(output_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        fieldnames = list(rows[0].keys())
        with out_path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

        return rows

    def export_sample_images(
        self,
        images: np.ndarray,
        labels: np.ndarray,
        label_names: list[str],
        output_dir: str | Path,
        class_metadata: dict[int, tuple[str, str]] | None = None,
    ) -> list[dict[str, Any]]:
        """Xuất 1 ảnh mẫu thật định dạng .png cho mỗi lớp để làm minh chứng dataset (Yêu cầu 1 PDF)."""
        out_dir = Path(output_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        metadata = class_metadata if class_metadata is not None else GTSRB_CLASS_METADATA

        images_arr = np.asarray(images)
        labels_arr = np.asarray(labels, dtype=np.int64)
        manifest: list[dict[str, Any]] = []

        for class_id, sign_name in enumerate(label_names):
            matches = np.where(labels_arr == class_id)[0]
            if matches.size == 0:
                continue
            # Chọn ảnh ở giữa lớp để tránh các frame đầu/cuối quá mờ
            chosen_idx = int(matches[matches.size // 2])
            img_arr = images_arr[chosen_idx]
            if img_arr.dtype != np.uint8:
                img_arr = np.clip(img_arr, 0, 255).astype(np.uint8)

            filename = f"class_{class_id:02d}.png"
            file_path = out_dir / filename
            Image.fromarray(img_arr).save(file_path, format="PNG")

            vi_name, group_name = metadata.get(class_id, (sign_name, "Khác"))
            manifest.append(
                {
                    "ClassId": class_id,
                    "SignName": sign_name,
                    "SignNameVi": vi_name,
                    "Group": group_name,
                    "source_index": chosen_idx,
                    "filename": filename,
                    "format": "PNG",
                    "size": [int(img_arr.shape[1]), int(img_arr.shape[0])],
                }
            )

        manifest_path = out_dir / "manifest.json"
        manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
        return manifest

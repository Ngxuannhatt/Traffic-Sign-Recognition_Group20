"""Kiểm tra kỹ thuật và thống kê phân bố dữ liệu GTSRB (Mục 2.1 — Thành viên A)."""


class DatasetInspector:
    """Kiểm tra shape, dtype, pixel min/max, NaN và thống kê số lượng ảnh theo 43 lớp."""

    def summarize_split(self, images, labels, split_name: str) -> dict:
        """Trả về thông tin thống kê kỹ thuật của một tập dữ liệu."""
        raise NotImplementedError

    def check_invalid_values(self, images, labels, num_classes: int = 43) -> dict:
        """Kiểm tra giá trị NaN/Inf và nhãn nằm ngoài khoảng [0, num_classes - 1]."""
        raise NotImplementedError

    def count_classes(self, labels, num_classes: int = 43) -> dict[int, int]:
        """Đếm số lượng ảnh cho từng lớp."""
        raise NotImplementedError

    def export_class_distribution(self, train_y, valid_y, test_y, label_names: list[str], output_path: str) -> None:
        """Xuất bảng thống kê phân bố 43 lớp ra file CSV."""
        raise NotImplementedError

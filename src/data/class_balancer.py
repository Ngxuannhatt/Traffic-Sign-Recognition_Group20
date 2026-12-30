"""Xử lý mất cân bằng lớp cho tập huấn luyện (Mục 2.1 — Thành viên A)."""


class ClassBalancer:
    """Cung cấp chiến lược cân bằng lớp (class weights hoặc oversampling) chỉ áp dụng cho tập Train."""

    def compute_class_weights(self, labels) -> dict[int, float]:
        """Tính trọng số lớp tỉ lệ nghịch với tần suất xuất hiện."""
        raise NotImplementedError

    def oversample(self, images, labels, target_count: int | None = None):
        """Tăng mẫu các lớp thiểu số trong tập Train."""
        raise NotImplementedError

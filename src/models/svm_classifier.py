"""Mô hình tham chiếu SVM cho phân loại đặc trưng cổ điển (Mục 2.4 — Thành viên B)."""


class SVMClassifier:
    """Bao bọc mô hình Support Vector Machine (scikit-learn)."""

    def __init__(self, kernel: str = "rbf", c_value: float = 10.0) -> None:
        self.kernel = kernel
        self.c_value = c_value
        self.model = None

    def build(self):
        """Khởi tạo bộ phân loại SVM."""
        raise NotImplementedError

    def save(self, path: str) -> None:
        """Lưu mô hình ra file pickle/joblib."""
        raise NotImplementedError

    def load(self, path: str) -> None:
        """Nạp mô hình đã lưu."""
        raise NotImplementedError

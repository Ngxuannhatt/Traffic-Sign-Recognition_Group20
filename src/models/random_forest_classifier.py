"""Mô hình tham chiếu Random Forest tùy chọn (Mục 2.4 — Thành viên B)."""


class RFClassifier:
    """Bao bọc mô hình Random Forest (scikit-learn)."""

    def __init__(self, n_estimators: int = 200, random_state: int = 42) -> None:
        self.n_estimators = n_estimators
        self.random_state = random_state
        self.model = None

    def build(self):
        """Khởi tạo bộ phân loại Random Forest."""
        raise NotImplementedError

    def save(self, path: str) -> None:
        """Lưu mô hình ra file."""
        raise NotImplementedError

    def load(self, path: str) -> None:
        """Nạp mô hình đã lưu."""
        raise NotImplementedError

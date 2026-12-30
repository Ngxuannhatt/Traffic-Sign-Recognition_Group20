"""Huấn luyện mô hình Machine Learning truyền thống (Mục 2.4 — Thành viên B)."""


class MLTrainer:
    """Điều phối huấn luyện SVM / Random Forest và đo thời gian train."""

    def __init__(self, model) -> None:
        self.model = model

    def train(self, x_train, y_train) -> dict:
        """Huấn luyện mô hình và trả về thông tin thời gian train."""
        raise NotImplementedError

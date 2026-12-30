"""Kiến trúc CNN chính cho bài toán phân loại 43 biển báo giao thông (Mục 1.3 — Thành viên B)."""


class TrafficSignCNN:
    """Custom CNN gồm các khối Conv2D + BatchNorm + MaxPool + Dropout."""

    def __init__(
        self,
        input_shape: tuple[int, int, int],
        num_classes: int = 43,
        dropout_rate: float = 0.5,
        learning_rate: float = 1e-3,
    ) -> None:
        self.input_shape = input_shape
        self.num_classes = num_classes
        self.dropout_rate = dropout_rate
        self.learning_rate = learning_rate

    def build(self):
        """Xây dựng và compile kiến trúc CNN chính."""
        raise NotImplementedError

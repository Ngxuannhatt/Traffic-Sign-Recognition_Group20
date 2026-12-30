"""Huấn luyện mô hình CNN kèm callbacks chống overfitting (Mục 1.3 — Thành viên B)."""


class CNNTrainer:
    """Quản lý EarlyStopping, ReduceLROnPlateau, ModelCheckpoint và lưu history."""

    def __init__(self, model, output_dir: str) -> None:
        self.model = model
        self.output_dir = output_dir

    def train(
        self,
        x_train,
        y_train,
        x_valid,
        y_valid,
        epochs: int = 30,
        batch_size: int = 64,
        class_weights: dict | None = None,
    ):
        """Thực thi huấn luyện và trả về lịch sử training."""
        raise NotImplementedError

    def save_history(self, history, filename: str = "history.json") -> None:
        """Lưu lịch sử Accuracy/Loss ra JSON hoặc CSV."""
        raise NotImplementedError

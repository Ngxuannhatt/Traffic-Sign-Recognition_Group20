"""Chuẩn hóa giá trị pixel ảnh (/255.0, Mean, STD) (Mục 1.2 — Thành viên A)."""


class ImageNormalizer:
    """Chuẩn hóa tensor ảnh bằng thang [0, 1] và thống kê Mean/STD."""

    def __init__(self, scale: float = 255.0, mean=None, std=None) -> None:
        self.scale = scale
        self.mean = mean
        self.std = std

    def fit(self, train_images) -> None:
        """Tính mean và std từ tập Train."""
        raise NotImplementedError

    def transform(self, images):
        """Chuẩn hóa ảnh theo cấu hình scale, mean và std."""
        raise NotImplementedError

"""Tăng cường dữ liệu hình học & ánh sáng chỉ cho tập Train (Mục 1.2 — Thành viên A)."""


class ImageAugmentor:
    """Xoay nhẹ, dịch chuyển, phóng to/thu nhỏ và chỉnh độ sáng/tương phản.

    Lưu ý: Không áp dụng phép lật ngang/dọc vì làm sai nhãn biển báo giao thông.
    """

    def __init__(
        self,
        max_rotation_deg: float = 12.0,
        max_shift: float = 0.1,
        zoom_range: tuple[float, float] = (0.9, 1.1),
        brightness_range: tuple[float, float] = (0.8, 1.2),
        seed: int = 42,
    ) -> None:
        self.max_rotation_deg = max_rotation_deg
        self.max_shift = max_shift
        self.zoom_range = zoom_range
        self.brightness_range = brightness_range
        self.seed = seed

    def augment_image(self, image):
        """Áp dụng ngẫu nhiên các phép biến đổi hợp lệ lên một ảnh."""
        raise NotImplementedError

    def augment_batch(self, images, labels):
        """Sinh dữ liệu tăng cường cho một batch ảnh Train."""
        raise NotImplementedError

"""Lọc nhiễu ảnh bằng Gaussian Blur hoặc Median Filter (Mục 1.2 — Thành viên A)."""


class NoiseFilter:
    """Áp dụng bộ lọc khử nhiễu và làm nét ảnh biển báo."""

    def __init__(self, method: str = "gaussian", kernel_size: int = 3) -> None:
        self.method = method
        self.kernel_size = kernel_size

    def apply(self, image):
        """Lọc nhiễu cho một ảnh."""
        raise NotImplementedError

    def apply_sharpening(self, image):
        """Tăng độ nét biên cạnh cho ảnh mờ."""
        raise NotImplementedError

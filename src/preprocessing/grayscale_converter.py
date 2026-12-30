"""Chuyển đổi ảnh RGB sang ảnh xám Grayscale (Mục 1.2 — Thành viên A)."""


class GrayscaleConverter:
    """Chuyển đổi ảnh màu 3 kênh sang ảnh xám 1 kênh."""

    def convert(self, image):
        """Chuyển đổi một ảnh RGB/BGR sang Grayscale."""
        raise NotImplementedError

    def convert_batch(self, images):
        """Chuyển đổi một batch ảnh sang Grayscale."""
        raise NotImplementedError

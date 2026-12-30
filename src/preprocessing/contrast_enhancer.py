"""Cân bằng lược đồ xám và tăng cường độ tương phản CLAHE (Mục 1.2 — Thành viên A)."""


class ContrastEnhancer:
    """Hỗ trợ Histogram Equalization toàn cục và CLAHE cục bộ."""

    def __init__(self, method: str = "clahe", clip_limit: float = 2.0, tile_grid_size: tuple[int, int] = (4, 4)) -> None:
        self.method = method
        self.clip_limit = clip_limit
        self.tile_grid_size = tile_grid_size

    def enhance(self, image):
        """Tăng cường độ tương phản cho một ảnh (Grayscale hoặc kênh L/V)."""
        raise NotImplementedError

    def enhance_batch(self, images):
        """Tăng cường độ tương phản cho một batch ảnh."""
        raise NotImplementedError

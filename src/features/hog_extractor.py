"""Trích xuất đặc trưng HOG (Histogram of Oriented Gradients) (Mục 2.4 — Thành viên B)."""


class HOGExtractor:
    """Trích xuất vector đặc trưng biên/cạnh và ảnh trực quan hóa HOG."""

    def __init__(
        self,
        orientations: int = 9,
        pixels_per_cell: tuple[int, int] = (4, 4),
        cells_per_block: tuple[int, int] = (2, 2),
    ) -> None:
        self.orientations = orientations
        self.pixels_per_cell = pixels_per_cell
        self.cells_per_block = cells_per_block

    def extract(self, image, visualize: bool = False):
        """Trích xuất đặc trưng HOG cho một ảnh."""
        raise NotImplementedError

    def extract_batch(self, images):
        """Trích xuất đặc trưng HOG cho toàn bộ tập ảnh."""
        raise NotImplementedError

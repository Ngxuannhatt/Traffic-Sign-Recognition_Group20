"""Trích xuất đặc trưng Color Histogram trong không gian màu HSV (Mục 2.4 — Thành viên B)."""


class HSVHistogramExtractor:
    """Trích xuất đặc trưng phân bố màu sắc (giữ thông tin màu đỏ/xanh/vàng của biển báo)."""

    def __init__(self, bins: tuple[int, int, int] = (8, 8, 8)) -> None:
        self.bins = bins

    def extract(self, image):
        """Tính histogram HSV chuẩn hóa cho một ảnh RGB/BGR."""
        raise NotImplementedError

    def extract_batch(self, images):
        """Tính histogram HSV cho một batch ảnh."""
        raise NotImplementedError

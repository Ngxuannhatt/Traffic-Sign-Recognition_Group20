"""Kết hợp đa đặc trưng cổ điển (HOG + HSV Histogram) (Mục 2.4 — Thành viên B)."""


class FeatureFusion:
    """Ghép nối vector đặc trưng HOG và HSV thành một vector đầu vào duy nhất cho ML."""

    def __init__(self, hog_extractor=None, hsv_extractor=None) -> None:
        self.hog_extractor = hog_extractor
        self.hsv_extractor = hsv_extractor

    def transform(self, images):
        """Trích xuất và ghép nối các đặc trưng đã cấu hình."""
        raise NotImplementedError

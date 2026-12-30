"""Trực quan hóa đặc trưng HOG và Color Histogram HSV (Mục 3.3 — Thành viên B)."""


class FeatureVisualizer:
    """Vẽ ảnh HOG và biểu đồ phân bố màu HSV cho các biển báo tiêu biểu."""

    def plot_hog_samples(self, images, hog_images, titles: list[str], output_path: str) -> None:
        """Vẽ so sánh ảnh gốc và ảnh đặc trưng HOG."""
        raise NotImplementedError

    def plot_hsv_histogram(self, image, title: str, output_path: str) -> None:
        """Vẽ biểu đồ màu HSV của một ảnh biển báo."""
        raise NotImplementedError

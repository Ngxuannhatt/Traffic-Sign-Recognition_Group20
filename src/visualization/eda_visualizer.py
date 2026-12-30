"""Trực quan hóa dữ liệu EDA và lưới 43 biển báo mẫu (Mục 3.3 — Thành viên B)."""


class EDAVisualizer:
    """Vẽ biểu đồ phân bố lớp và lưới ảnh mẫu có đánh số/chú thích rõ ràng."""

    def plot_class_distribution(self, class_counts: dict[int, int], label_names: list[str], output_path: str) -> None:
        """Vẽ biểu đồ cột phân bố số lượng ảnh của 43 lớp."""
        raise NotImplementedError

    def plot_sample_grid(self, images, labels, label_names: list[str], output_path: str) -> None:
        """Vẽ lưới ảnh mẫu đại diện cho cả 43 lớp."""
        raise NotImplementedError

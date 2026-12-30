"""So sánh định lượng giữa mô hình truyền thống, mô hình gốc và cải tiến (Mục 2.4 — Thành viên B)."""


class ModelComparator:
    """Tổng hợp và xuất bảng so sánh các mô hình/phương pháp."""

    def __init__(self) -> None:
        self.results: list[dict] = []

    def add_result(self, name: str, metrics: dict) -> None:
        """Thêm kết quả đánh giá của một mô hình."""
        raise NotImplementedError

    def export_comparison_table(self, output_path: str) -> None:
        """Lưu bảng so sánh tổng hợp ra CSV/Markdown."""
        raise NotImplementedError

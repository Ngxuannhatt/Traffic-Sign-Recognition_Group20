"""Đánh giá độ bền vững và thí nghiệm ablation trên ảnh điều kiện xấu (Mục 2.5 — Thành viên A)."""


class RobustnessEvaluator:
    """So sánh độ chính xác mô hình khi có và không có bước tiền xử lý dưới nhiều dạng nhiễu."""

    def __init__(self, corruption_generator) -> None:
        self.corruption_generator = corruption_generator

    def evaluate_under_corruptions(self, model, x_test, y_test, preprocessing_pipeline=None) -> dict:
        """Đo Accuracy trên từng loại ảnh xấu và trả về bảng tổng hợp."""
        raise NotImplementedError

    def export_results(self, results: dict, output_path: str) -> None:
        """Lưu kết quả đánh giá độ bền vững ra CSV."""
        raise NotImplementedError

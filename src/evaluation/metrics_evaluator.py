"""Đánh giá mô hình bằng Accuracy, Precision, Recall, F1 và tốc độ FPS/ms (Mục 2.2 — Thành viên B)."""


class MetricsEvaluator:
    """Thu thập đầy đủ các độ đo định lượng và tốc độ suy luận."""

    def evaluate(self, model, x_test, y_test, label_names: list[str] | None = None) -> dict:
        """Tính Accuracy, Macro/Weighted Precision, Recall, F1 và classification report."""
        raise NotImplementedError

    def measure_inference_speed(self, model, sample_images, warmup_runs: int = 10) -> dict:
        """Đo thời gian suy luận trung bình (ms/ảnh) và FPS."""
        raise NotImplementedError

    def export_report(self, report_dict: dict, output_path: str) -> None:
        """Xuất báo cáo chi tiết từng lớp ra file CSV."""
        raise NotImplementedError

"""Vẽ Learning Curve, Confusion Matrix và biểu đồ độ bền vững (Mục 3.3)."""


class TrainingVisualizer:
    """Hỗ trợ xuất các biểu đồ đánh giá chất lượng cao đưa vào báo cáo."""

    def plot_learning_curves(self, history: dict, output_path: str) -> None:
        """Vẽ biểu đồ Accuracy và Loss theo epoch (Train vs Valid)."""
        raise NotImplementedError

    def plot_confusion_matrix(self, cm, label_names: list[str], output_path: str) -> None:
        """Vẽ heatmap Confusion Matrix 43x43."""
        raise NotImplementedError

    def plot_robustness_comparison(self, results: dict, output_path: str) -> None:
        """Vẽ biểu đồ cột so sánh khả năng chịu nhiễu có vs không có tiền xử lý."""
        raise NotImplementedError

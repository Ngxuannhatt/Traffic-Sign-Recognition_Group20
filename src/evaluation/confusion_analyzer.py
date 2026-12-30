"""Phân tích ma trận nhầm lẫn và các trường hợp dự đoán sai (Mục 2.3 — Thành viên B)."""


class ConfusionAnalyzer:
    """Tính Confusion Matrix 43x43 và trích xuất Top các cặp biển báo hay nhầm lẫn."""

    def compute_matrix(self, y_true, y_pred, num_classes: int = 43):
        """Tính ma trận nhầm lẫn."""
        raise NotImplementedError

    def get_top_confused_pairs(self, cm, label_names: list[str], top_k: int = 10) -> list[dict]:
        """Trích xuất Top K cặp nhãn (thực tế, dự đoán) bị nhầm nhiều nhất."""
        raise NotImplementedError

    def get_error_samples(self, images, y_true, y_pred, max_samples: int = 20):
        """Lấy danh sách các ảnh bị dự đoán sai kèm nhãn đúng và nhãn dự đoán."""
        raise NotImplementedError

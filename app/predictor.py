"""Thực thi suy luận Top-K và trả về ảnh trung gian cho giao diện Demo (Mục 1.5 — Thành viên B)."""


class TrafficSignPredictor:
    """Kết nối PreprocessingPipeline với mô hình CNN đã huấn luyện."""

    def __init__(self, model_path: str, preprocessing_pipeline, label_names: list[str]) -> None:
        self.model_path = model_path
        self.preprocessing_pipeline = preprocessing_pipeline
        self.label_names = label_names
        self.model = None

    def load_model(self) -> None:
        """Nạp trọng số mô hình đã huấn luyện."""
        raise NotImplementedError

    def predict(self, image, top_k: int = 3) -> dict:
        """Dự đoán 1 ảnh và trả về Top-K nhãn, xác suất, thời gian (ms) và ảnh trung gian."""
        raise NotImplementedError

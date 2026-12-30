"""Xử lý khung hình từ video hoặc camera trực tiếp cho Demo (Mục 1.5 — Thành viên B)."""


class VideoProcessor:
    """Đọc frame từ file video/webcam, gọi TrafficSignPredictor và gắn nhãn lên frame."""

    def __init__(self, predictor) -> None:
        self.predictor = predictor

    def process_frame(self, frame):
        """Phân loại một khung hình và vẽ kết quả kèm FPS."""
        raise NotImplementedError

    def run_video(self, video_source=0) -> None:
        """Chạy vòng lặp đọc video hoặc webcam (0)."""
        raise NotImplementedError

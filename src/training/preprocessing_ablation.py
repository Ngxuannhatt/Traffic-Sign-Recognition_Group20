"""Thực nghiệm so sánh các bộ tiền xử lý data0..data8 (Mục 1.4 — Thành viên A)."""


class PreprocessingAblationRunner:
    """Huấn luyện cùng 1 kiến trúc CNN chuẩn trên nhiều phiên bản dữ liệu để chọn bộ tối ưu."""

    def __init__(self, dataset_loader, output_dir: str) -> None:
        self.dataset_loader = dataset_loader
        self.output_dir = output_dir

    def run(self, data_indices: list[int], epochs: int = 15, batch_size: int = 64):
        """Chạy thực nghiệm cho danh sách data{i}.pickle và xuất bảng so sánh."""
        raise NotImplementedError

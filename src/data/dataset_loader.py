"""Nạp dữ liệu GTSRB từ các file pickle và label_names.csv (Mục 2.1 — Thành viên A)."""


class DatasetLoader:
    """Đọc dữ liệu train/valid/test, data0..data8 và ánh xạ nhãn."""

    def __init__(self, data_dir: str) -> None:
        self.data_dir = data_dir

    def load_pickle(self, filename: str):
        """Đọc một file .pickle và trả về dictionary chứa features, labels, sizes, coords."""
        raise NotImplementedError

    def load_preprocessed_dataset(self, index: int):
        """Đọc bộ dữ liệu tiền xử lý sẵn data{index}.pickle (index từ 0 đến 8)."""
        raise NotImplementedError

    def load_label_names(self, csv_filename: str = "label_names.csv") -> list[str]:
        """Đọc tên 43 loại biển báo từ file CSV."""
        raise NotImplementedError

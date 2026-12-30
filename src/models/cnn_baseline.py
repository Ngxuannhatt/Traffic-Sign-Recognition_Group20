"""Kiến trúc CNN chuẩn cố định dùng so sánh các bộ data0..data8 (Mục 1.4 — Thành viên A)."""


class CNNBaseline:
    """Mô hình CNN cơ sở cố định nhằm đánh giá công bằng hiệu quả tiền xử lý ảnh."""

    def __init__(self, input_shape: tuple[int, int, int], num_classes: int = 43) -> None:
        self.input_shape = input_shape
        self.num_classes = num_classes

    def build(self):
        """Xây dựng và compile kiến trúc CNN cơ sở."""
        raise NotImplementedError

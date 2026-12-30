"""Factory khởi tạo mô hình theo tên cấu hình (Mục 1.3 & 2.4)."""


class ModelFactory:
    """Tạo thể hiện mô hình (svm, rf, cnn_baseline, cnn_main) từ tên và tham số."""

    @staticmethod
    def create(model_name: str, **kwargs):
        """Khởi tạo và trả về mô hình tương ứng."""
        raise NotImplementedError

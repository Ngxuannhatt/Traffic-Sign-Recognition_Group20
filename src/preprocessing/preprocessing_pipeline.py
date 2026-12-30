"""Pipeline tiền xử lý thống nhất dùng chung cho huấn luyện và Demo (Mục 1.2 — Thành viên A)."""


class PreprocessingPipeline:
    """Kết hợp tuần tự: Resize -> NoiseFilter -> Grayscale -> ContrastEnhancer -> ImageNormalizer."""

    def __init__(
        self,
        target_size: tuple[int, int] = (32, 32),
        use_grayscale: bool = True,
        noise_filter=None,
        contrast_enhancer=None,
        normalizer=None,
    ) -> None:
        self.target_size = target_size
        self.use_grayscale = use_grayscale
        self.noise_filter = noise_filter
        self.contrast_enhancer = contrast_enhancer
        self.normalizer = normalizer

    def process_with_intermediates(self, image) -> dict:
        """Xử lý 1 ảnh và trả về toàn bộ ảnh trung gian phục vụ trực quan hóa & Demo (Mục 1.5)."""
        raise NotImplementedError

    def process(self, image):
        """Xử lý 1 ảnh và trả về tensor cuối cùng đúng định dạng mô hình."""
        raise NotImplementedError

    def process_batch(self, images):
        """Xử lý một batch ảnh."""
        raise NotImplementedError

"""Trực quan hóa ảnh trước/sau tiền xử lý và Augmentation (Mục 1.2 & 3.3)."""


class PreprocessingVisualizer:
    """Vẽ hình so sánh từng bước xử lý ảnh số rõ nét."""

    def plot_step_comparison(self, intermediates: list[dict], output_path: str) -> None:
        """Vẽ lưới ảnh gốc -> Grayscale -> NoiseFilter -> CLAHE -> Normalized."""
        raise NotImplementedError

    def plot_augmentation_examples(self, original_images, augmented_images, output_path: str) -> None:
        """Vẽ minh họa trước và sau Data Augmentation."""
        raise NotImplementedError

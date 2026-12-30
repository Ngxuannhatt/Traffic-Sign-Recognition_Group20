"""Cấu hình trung tâm cho toàn bộ dự án Traffic Sign Recognition (GTSRB)."""

from dataclasses import dataclass
from pathlib import Path


@dataclass
class ProjectConfig:
    """Lưu trữ đường dẫn, kích thước ảnh và siêu tham số mặc định."""

    project_root: Path = Path(__file__).resolve().parent.parent
    data_dir: Path = project_root / "archive"
    label_names_path: Path = data_dir / "label_names.csv"
    models_dir: Path = project_root / "models"
    results_dir: Path = project_root / "results"
    sample_images_dir: Path = project_root / "app" / "sample_images"

    image_size: tuple[int, int] = (32, 32)
    num_classes: int = 43
    random_seed: int = 42

    batch_size: int = 64
    epochs: int = 30
    learning_rate: float = 1e-3
    dropout_rate: float = 0.5

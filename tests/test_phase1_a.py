"""Bộ test nghiệm thu đầy đủ cho Phase 1 — Phần A (A1.1, A1.2, A1.3).

Đã đối chiếu đầy đủ với YeuCau_DoAn_XuLyAnh.pdf, RANG_BUOC_DU_AN.md và 8 Slide bài giảng HCMUTE.
"""

from __future__ import annotations

import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from configs.config import ProjectConfig
from src.data.dataset_inspector import GTSRB_CLASS_METADATA, DatasetInspector
from src.data.dataset_loader import DatasetLoader


class TestPhase1PartA(unittest.TestCase):
    """Kiểm thử toàn bộ tiêu chí nghiệm thu của Phase 1 — Phần A."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.config = ProjectConfig()
        cls.loader = DatasetLoader(cls.config.data_dir)
        cls.inspector = DatasetInspector()
        cls.eda_dir = cls.config.results_dir / "eda"

    # --- Ràng buộc tổng & đối chiếu slide ---
    def test_constraints_document_and_worklog_slide_notes(self) -> None:
        constraints_path = self.config.project_root / "RANG_BUOC_DU_AN.md"
        self.assertTrue(constraints_path.is_file(), "Thiếu file ràng buộc tổng RANG_BUOC_DU_AN.md")
        c_text = constraints_path.read_text(encoding="utf-8")
        for kw in [
            "40 trang",
            "IEEE",
            "Lật ngang",
            "Data Leakage",
            "pseudo-code",
            "lecture01-introduction_buoi1.pdf",
            "lecture02-digitalimagefundamentals_buoi2.pdf",
            "gioi_thieu_opencv.pdf",
            "lecture03-filteringinspatialdomain.pdf",
            "lecture04-filteringinfrequencydomain_tuan03.pdf",
            "hinhthai_tuan05_buoi1.pdf",
            "phanvung_anh.pdf",
            "Chuong6_Trich_Dac_Diem.pdf",
        ]:
            self.assertIn(kw, c_text, f"RANG_BUOC_DU_AN.md thiếu nội dung bắt buộc: {kw}")

        worklog_text = (self.config.project_root / "worklog.md").read_text(encoding="utf-8")
        self.assertIn("Bám sát Slide:", worklog_text)
        self.assertIn("≥ 40 trang", worklog_text)
        self.assertIn("chuẩn IEEE", worklog_text)
        self.assertNotIn("Thành viên A (", worklog_text)  # đảm bảo giữ #### Nhiệm vụ ...

    # --- A1.1: Cấu trúc thư mục & requirements.txt ---
    def test_a1_1_project_structure(self) -> None:
        required_dirs = [
            "configs",
            "src/data",
            "src/preprocessing",
            "src/features",
            "src/models",
            "src/training",
            "src/evaluation",
            "src/visualization",
            "app/sample_images",
            "notebooks",
            "scripts",
            "models/baseline",
            "models/cnn",
            "results/eda",
            "results/eda/sample_images",
            "results/preprocessing",
            "results/baseline",
            "results/ablation",
            "results/evaluation",
            "tests",
            "report/figures",
            "report/slides",
        ]
        for rel in required_dirs:
            path = self.config.project_root / rel
            self.assertTrue(path.is_dir(), f"Thiếu thư mục chuẩn: {rel}")

    def test_a1_1_requirements_file(self) -> None:
        req_path = self.config.project_root / "requirements.txt"
        self.assertTrue(req_path.is_file(), "Thiếu file requirements.txt")
        content = req_path.read_text(encoding="utf-8")
        expected_packages = [
            "numpy",
            "opencv-python",
            "matplotlib",
            "scikit-learn",
            "scikit-image",
            "streamlit",
            "tqdm",
            "pandas",
            "seaborn",
        ]
        for pkg in expected_packages:
            self.assertIn(pkg, content, f"requirements.txt thiếu package: {pkg}")
        has_dl = ("torch" in content) or ("tensorflow" in content)
        self.assertTrue(has_dl, "requirements.txt phải có framework Deep Learning (torch hoặc tensorflow)")

    # --- A1.2: Sơ đồ pipeline tổng thể & tài liệu phân tích đầu vào ---
    def test_a1_2_pipeline_diagram_artifact(self) -> None:
        diagram_path = self.eda_dir / "pipeline_overview.png"
        self.assertTrue(diagram_path.is_file(), "Thiếu file results/eda/pipeline_overview.png")
        self.assertGreater(diagram_path.stat().st_size, 50_000, "Ảnh sơ đồ pipeline quá nhỏ, có thể bị lỗi")
        with Image.open(diagram_path) as img:
            self.assertEqual(img.format, "PNG")
            w, h = img.size
            self.assertGreaterEqual(w, 2000, f"Độ phân giải chiều ngang chưa đủ rõ nét: {w}px")
            self.assertGreaterEqual(h, 1000, f"Độ phân giải chiều dọc chưa đủ rõ nét: {h}px")

    def test_a1_2_input_analysis_document(self) -> None:
        doc_path = self.eda_dir / "input_analysis.md"
        self.assertTrue(doc_path.is_file(), "Thiếu file results/eda/input_analysis.md")
        text = doc_path.read_text(encoding="utf-8")
        required_keywords = [
            "Kaggle",
            "GTSRB",
            ".ppm",
            ".pickle",
            ".png",
            "32×32",
            "8`-bit",
            "RGB",
            "Grayscale",
            "43",
            "Lecture 01",
            "Lecture 02",
            "datasets_preparing.py",
            "data0.pickle",
            "data8.pickle",
            "KHÔNG dùng phép lật ngang/dọc",
            "Input – Output",
            "pipeline_overview.png",
            "class_distribution.csv",
            "sample_images/",
        ]
        for keyword in required_keywords:
            self.assertIn(keyword, text, f"input_analysis.md thiếu thông tin bắt buộc: {keyword}")

        # Kiểm tra bảng 43 lớp tiếng Việt có mặt đầy đủ trong input_analysis.md
        for class_id in range(43):
            vi_name, _ = GTSRB_CLASS_METADATA[class_id]
            self.assertIn(vi_name, text, f"input_analysis.md thiếu ý nghĩa tiếng Việt lớp {class_id}: {vi_name}")

    # --- A1.3: DatasetLoader & DatasetInspector unit + integration tests ---
    def test_a1_3_label_names(self) -> None:
        labels = self.loader.load_label_names()
        self.assertEqual(len(labels), 43)
        self.assertEqual(labels[14], "Stop")
        self.assertTrue(all(isinstance(name, str) and len(name) > 0 for name in labels))
        self.assertEqual(len(GTSRB_CLASS_METADATA), 43)

    def test_a1_3_invalid_loader_inputs(self) -> None:
        with self.assertRaises(ValueError):
            self.loader.load_split("unknown")
        with self.assertRaises(ValueError):
            self.loader.load_preprocessed_dataset(9)
        with self.assertRaises(FileNotFoundError):
            self.loader.load_pickle("non_existent.pickle")

    def test_a1_3_inspector_catches_invalid_data(self) -> None:
        bad_imgs = np.array([[[[np.nan, 0.0, np.inf]]]], dtype=np.float32)
        bad_labels = np.array([45], dtype=np.int64)
        report = self.inspector.check_invalid_values(bad_imgs, bad_labels, num_classes=43)
        self.assertFalse(report["is_valid"])
        self.assertEqual(report["image_nan_count"], 1)
        self.assertEqual(report["image_inf_count"], 1)
        self.assertEqual(report["out_of_range_labels"], 1)

    def test_a1_3_inspector_export_csv_unit(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_csv = Path(tmp) / "dist.csv"
            rows = self.inspector.export_class_distribution(
                train_y=np.array([0, 0, 1]),
                valid_y=np.array([0, 1]),
                test_y=np.array([1]),
                label_names=["Class 0", "Class 1"],
                output_path=out_csv,
            )
            self.assertTrue(out_csv.is_file())
            self.assertEqual(len(rows), 2)
            self.assertEqual(rows[0]["TotalCount"], 3)
            self.assertEqual(rows[1]["TotalCount"], 3)
            self.assertIn("SignNameVi", rows[0])
            self.assertIn("Group", rows[0])

    def test_a1_3_sample_png_evidence(self) -> None:
        samples_dir = self.eda_dir / "sample_images"
        manifest_path = samples_dir / "manifest.json"
        self.assertTrue(manifest_path.is_file(), "Thiếu manifest.json trong results/eda/sample_images/")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual(len(manifest), 43, "Phải xuất đủ 43 ảnh mẫu PNG đại diện cho 43 lớp")

        for item in manifest:
            img_path = samples_dir / item["filename"]
            self.assertTrue(img_path.is_file(), f"Thiếu ảnh mẫu: {img_path.name}")
            with Image.open(img_path) as img:
                self.assertEqual(img.format, "PNG")
                self.assertEqual(img.size, (32, 32))

    def test_a1_3_eda_summary_and_distribution_csv(self) -> None:
        summary_path = self.eda_dir / "eda_summary.json"
        csv_path = self.eda_dir / "class_distribution.csv"
        self.assertTrue(summary_path.is_file(), "Thiếu file results/eda/eda_summary.json")
        self.assertTrue(csv_path.is_file(), "Thiếu file results/eda/class_distribution.csv")

        summary = json.loads(summary_path.read_text(encoding="utf-8"))
        self.assertEqual(summary["num_classes"], 43)
        self.assertEqual(summary["exported_sample_pngs"], 43)

        for split in ("train", "valid", "test"):
            self.assertTrue(summary["validations"][split]["is_valid"], f"Tập {split} có dữ liệu không hợp lệ")
            self.assertEqual(summary["summaries"][split]["image_shape"], [32, 32, 3])
            self.assertEqual(summary["summaries"][split]["bit_depth"], 8)
            self.assertEqual(summary["summaries"][split]["intensity_levels"], 256)
            self.assertEqual(summary["summaries"][split]["num_unique_classes"], 43)
            self.assertEqual(summary["summaries"][split]["label_min"], 0)
            self.assertEqual(summary["summaries"][split]["label_max"], 42)
            self.assertIn("original_width_min", summary["summaries"][split])
            self.assertIn("bbox_width_min", summary["summaries"][split])

        with csv_path.open("r", encoding="utf-8", newline="") as f:
            reader = list(csv.DictReader(f))

        self.assertEqual(len(reader), 43, "class_distribution.csv phải có đúng 43 dòng lớp")
        class_ids = [int(r["ClassId"]) for r in reader]
        self.assertEqual(class_ids, list(range(43)), "ClassId phải liên tục từ 0 đến 42")

        train_sum = sum(int(r["TrainCount"]) for r in reader)
        valid_sum = sum(int(r["ValidCount"]) for r in reader)
        test_sum = sum(int(r["TestCount"]) for r in reader)
        total_sum = sum(int(r["TotalCount"]) for r in reader)

        self.assertEqual(train_sum, summary["summaries"]["train"]["num_samples"])
        self.assertEqual(valid_sum, summary["summaries"]["valid"]["num_samples"])
        self.assertEqual(test_sum, summary["summaries"]["test"]["num_samples"])
        self.assertEqual(total_sum, summary["split_ratios"]["total"])
        self.assertEqual(train_sum + valid_sum + test_sum, total_sum)

        for r in reader:
            self.assertIn("SignNameVi", r)
            self.assertIn("Group", r)
            for key, val in r.items():
                self.assertNotEqual(val.strip(), "", f"Ô trống tại cột {key}")
                self.assertNotIn("nan", val.lower(), f"Giá trị NaN tại cột {key}")

    def test_a1_3_raw_pickles_match_summary(self) -> None:
        summary = json.loads((self.eda_dir / "eda_summary.json").read_text(encoding="utf-8"))
        for split in ("train", "valid", "test"):
            payload = self.loader.load_split(split)
            for key in ("features", "labels", "sizes", "coords"):
                self.assertIn(key, payload, f"{split}.pickle thiếu khóa {key}")
            check = self.inspector.check_invalid_values(payload["features"], payload["labels"], num_classes=43)
            self.assertTrue(check["is_valid"], f"{split}.pickle thất bại kiểm tra NaN/Inf/nhãn")
            self.assertEqual(len(payload["features"]), summary["summaries"][split]["num_samples"])

    def test_a1_3_preprocessed_pickles_exist(self) -> None:
        for idx in range(9):
            p = self.config.data_dir / f"data{idx}.pickle"
            self.assertTrue(p.is_file(), f"Thiếu file {p.name}")


if __name__ == "__main__":
    unittest.main(verbosity=2)

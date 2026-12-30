"""Nạp dữ liệu GTSRB từ các file pickle và label_names.csv (Mục 2.1 — Thành viên A)."""

from __future__ import annotations

import csv
import pickle
from pathlib import Path
from typing import Any


class DatasetLoader:
    """Đọc dữ liệu train/valid/test, data0..data8 và ánh xạ nhãn GTSRB."""

    VALID_SPLITS = ("train", "valid", "test")

    def __init__(self, data_dir: str | Path) -> None:
        self.data_dir = Path(data_dir)
        if not self.data_dir.exists():
            raise FileNotFoundError(f"Thư mục dữ liệu không tồn tại: {self.data_dir}")

    def load_pickle(self, filename: str) -> dict[str, Any]:
        """Đọc một file .pickle và trả về dictionary dữ liệu."""
        file_path = self.data_dir / filename
        if not file_path.is_file():
            raise FileNotFoundError(f"Không tìm thấy file pickle: {file_path}")

        with file_path.open("rb") as f:
            data = pickle.load(f, encoding="latin1")

        if not isinstance(data, dict):
            raise ValueError(f"Dữ liệu trong {file_path} không phải dict (nhận {type(data).__name__}).")
        return data

    def load_split(self, split_name: str) -> dict[str, Any]:
        """Đọc tập dữ liệu gốc train.pickle, valid.pickle hoặc test.pickle."""
        if split_name not in self.VALID_SPLITS:
            raise ValueError(f"split_name phải thuộc {self.VALID_SPLITS}, nhận '{split_name}'.")
        return self.load_pickle(f"{split_name}.pickle")

    def load_preprocessed_dataset(self, index: int) -> dict[str, Any]:
        """Đọc bộ dữ liệu tiền xử lý sẵn data{index}.pickle (index từ 0 đến 8)."""
        if not isinstance(index, int) or not (0 <= index <= 8):
            raise ValueError(f"index phải là số nguyên trong đoạn [0, 8], nhận {index!r}.")
        return self.load_pickle(f"data{index}.pickle")

    def load_label_names(self, csv_filename: str = "label_names.csv") -> list[str]:
        """Đọc tên 43 loại biển báo theo thứ tự ClassId 0..42 từ file CSV."""
        csv_path = self.data_dir / csv_filename
        if not csv_path.is_file():
            raise FileNotFoundError(f"Không tìm thấy file nhãn: {csv_path}")

        mapping: dict[int, str] = {}
        with csv_path.open("r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            if not reader.fieldnames or "ClassId" not in reader.fieldnames or "SignName" not in reader.fieldnames:
                raise ValueError(f"File {csv_path} thiếu cột ClassId hoặc SignName.")
            for row in reader:
                class_id = int(row["ClassId"].strip())
                sign_name = row["SignName"].strip()
                mapping[class_id] = sign_name

        expected_ids = list(range(len(mapping)))
        if sorted(mapping.keys()) != expected_ids:
            raise ValueError("Danh sách ClassId trong CSV không liên tục từ 0 đến N-1.")
        return [mapping[i] for i in expected_ids]

"""Vẽ sơ đồ pipeline tổng thể của hệ thống nhận dạng biển báo giao thông (Mục 1.1 — Thành viên A).

Bám sát kiến thức 8 slide bài giảng (ThS. Phù Khắc Anh, HCMUTE) và YeuCau_DoAn_XuLyAnh.pdf.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


class PipelineVisualizer:
    """Xuất sơ đồ kiến trúc pipeline tổng thể rõ nét (300 DPI) cho báo cáo và nghiệm thu."""

    def plot_pipeline_overview(
        self,
        output_path: str | Path,
        total_samples: int | None = None,
        num_classes: int = 43,
        image_size: tuple[int, int] = (32, 32),
    ) -> Path:
        """Vẽ sơ đồ: Ảnh đầu vào → Tiền xử lý → Trích đặc trưng / CNN → Đánh giá → Demo."""
        out_path = Path(output_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)

        fig, ax = plt.subplots(figsize=(16.5, 7.6), dpi=300)
        fig.patch.set_facecolor("#FFFFFF")
        ax.set_facecolor("#FFFFFF")
        ax.set_xlim(0, 16.5)
        ax.set_ylim(0, 7.6)
        ax.axis("off")

        subtitle = (
            f"GTSRB (Kaggle) — {num_classes} lớp | Ảnh chuẩn: {image_size[0]}×{image_size[1]} (8-bit RGB/Gray)"
        )
        if total_samples is not None:
            subtitle += f" | Tổng mẫu: {total_samples:,}"
        subtitle += " | Bám sát Slide HCMUTE"

        ax.text(
            8.25,
            7.0,
            "SƠ ĐỒ PIPELINE TỔNG THỂ: NHẬN DẠNG TÍN HIỆU GIAO THÔNG",
            ha="center",
            va="center",
            fontsize=15.5,
            fontweight="bold",
            color="#102A43",
        )
        ax.text(
            8.25,
            6.56,
            subtitle,
            ha="center",
            va="center",
            fontsize=10.3,
            color="#486581",
        )

        def draw_box(
            x: float,
            y: float,
            w: float,
            h: float,
            title: str,
            body: str,
            facecolor: str,
            edgecolor: str,
            badge: str | None = None,
            badge_color: str = "#1D4ED8",
            slide_note: str | None = None,
        ) -> None:
            box = FancyBboxPatch(
                (x, y),
                w,
                h,
                boxstyle="round,pad=0.06,rounding_size=0.18",
                linewidth=1.9,
                edgecolor=edgecolor,
                facecolor=facecolor,
                zorder=2,
            )
            ax.add_patch(box)

            if badge:
                pill_w = max(1.15, len(badge) * 0.088 + 0.28)
                pill = FancyBboxPatch(
                    (x + 0.14, y + h - 0.36),
                    pill_w,
                    0.26,
                    boxstyle="round,pad=0.02,rounding_size=0.09",
                    linewidth=0,
                    facecolor=badge_color,
                    zorder=3,
                )
                ax.add_patch(pill)
                ax.text(
                    x + 0.14 + pill_w / 2,
                    y + h - 0.23,
                    badge,
                    ha="center",
                    va="center",
                    fontsize=7.0,
                    fontweight="bold",
                    color="#FFFFFF",
                    zorder=4,
                )
                title_y = y + h - 0.68
            else:
                title_y = y + h - 0.42

            ax.text(
                x + w / 2,
                title_y,
                title,
                ha="center",
                va="center",
                fontsize=10.0,
                fontweight="bold",
                color="#102A43",
                zorder=3,
            )

            bottom_pad = 0.36 if slide_note else 0.08
            body_center_y = (y + bottom_pad + title_y - 0.16) / 2
            ax.text(
                x + w / 2,
                body_center_y,
                body,
                ha="center",
                va="center",
                fontsize=8.0,
                color="#243B53",
                linespacing=1.42,
                zorder=3,
            )

            if slide_note:
                ax.text(
                    x + w / 2,
                    y + 0.18,
                    slide_note,
                    ha="center",
                    va="center",
                    fontsize=6.9,
                    style="italic",
                    color="#486581",
                    zorder=3,
                )

        def draw_arrow(x1: float, y1: float, x2: float, y2: float, color: str = "#334E68", rad: float = 0.0) -> None:
            arrow = FancyArrowPatch(
                (x1, y1),
                (x2, y2),
                arrowstyle="-|>,head_length=7,head_width=4.2",
                linewidth=1.8,
                color=color,
                connectionstyle=f"arc3,rad={rad}",
                zorder=1,
            )
            ax.add_patch(arrow)

        # Stage 1: Input
        draw_box(
            0.35,
            2.15,
            2.45,
            3.1,
            "1. Dữ liệu đầu vào",
            "• GTSRB (Kaggle)\n• Gốc .ppm → .pickle / .png\n• Ảnh / Video / Camera\n• 32×32 px, 8-bit RGB\n• 43 lớp (0–42)\n• Chia Train/Valid/Test",
            facecolor="#EFF6FF",
            edgecolor="#2563EB",
            badge="Mục 1.1 / 2.1",
            badge_color="#2563EB",
            slide_note="Slide: Lecture 01 & 02",
        )

        # Stage 2: Preprocessing
        draw_box(
            3.35,
            1.95,
            2.95,
            3.5,
            "2. Tiền xử lý ảnh số",
            "• Resize chuẩn 32×32\n• Gaussian / Median Blur\n• RGB → Grayscale\n• Gamma / LUT / HistEq\n• CLAHE (cân bằng cục bộ)\n• Chuẩn hóa /255, Mean/STD\n• Augment (KHÔNG Flip!)",
            facecolor="#ECFDF5",
            edgecolor="#059669",
            badge="Mục 1.2",
            badge_color="#059669",
            slide_note="Slide: OpenCV & Lecture 03",
        )

        # Background grouping panel for dual branch
        group = FancyBboxPatch(
            (6.7, 1.08),
            6.15,
            5.06,
            boxstyle="round,pad=0.05,rounding_size=0.2",
            linewidth=1.2,
            linestyle="--",
            edgecolor="#9FB3C8",
            facecolor="#F8FAFC",
            zorder=0,
        )
        ax.add_patch(group)
        ax.text(
            9.775,
            6.05,
            "Hai nhánh xử lý & nhận dạng song song để so sánh khoa học",
            ha="center",
            va="center",
            fontsize=8.3,
            style="italic",
            color="#486581",
            bbox=dict(boxstyle="round,pad=0.22", facecolor="#FFFFFF", edgecolor="#CBD5E1", linewidth=0.8),
            zorder=2,
        )

        # Stage 3A: Traditional DIP + ML Branch
        draw_box(
            6.95,
            3.82,
            2.82,
            1.92,
            "3A. Trích đặc trưng cổ điển",
            "• HOG (cell 8×8 / 4×4)\n• HSV Histogram (màu sắc)\n• Biên Sobel / Canny\n• Mở rộng: Hu / LBPH / SIFT",
            facecolor="#FFFBEB",
            edgecolor="#D97706",
            badge="Mục 2.4",
            badge_color="#D97706",
            slide_note="Slide: Phân vùng & Chương 6",
        )
        draw_box(
            10.22,
            3.82,
            2.38,
            1.92,
            "4A. Mô hình Baseline",
            "• SVM / Random Forest\n• Mốc tham chiếu truyền thống\n• Đo Acc, F1, FPS\n• So sánh với CNN",
            facecolor="#FEF3C7",
            edgecolor="#B45309",
            badge="Baseline",
            badge_color="#B45309",
            slide_note="Slide: Chương 6 (Phân loại)",
        )

        # Stage 3B: Deep Learning Branch
        draw_box(
            6.95,
            1.35,
            2.82,
            2.05,
            "3B. Học sâu (CNN)",
            "• CNNBaseline (data0..data8)\n• TrafficSignCNN (PyTorch)\n• Conv2D + BatchNorm + Pool\n• Cải tiến: CLAHE/Gamma/FFT",
            facecolor="#F5F3FF",
            edgecolor="#7C3AED",
            badge="Mục 1.3 / 1.4",
            badge_color="#7C3AED",
            slide_note="Slide: Lecture 03 & 04",
        )
        draw_box(
            10.22,
            1.35,
            2.38,
            2.05,
            "4B. Phân loại 43 lớp",
            "• Softmax xác suất 0–42\n• Dropout + EarlyStopping\n• ReduceLROnPlateau\n• Mục tiêu Acc ≥ 95%",
            facecolor="#EDE9FE",
            edgecolor="#6D28D9",
            badge="Chính",
            badge_color="#6D28D9",
            slide_note="Epoch, BS, Optimizer, LR",
        )

        # Stage 5: Output & Demo
        draw_box(
            13.2,
            2.1,
            2.95,
            3.2,
            "5. Đầu ra & Demo UI",
            "• Nhãn biển báo (0–42)\n• Top-3 score + FPS/ms\n• Ảnh gốc & ảnh trung gian\n• Optional: HSV + Morph +\n  findContours (ảnh/video)\n• Confusion Matrix & Ablation",
            facecolor="#FFF1F2",
            edgecolor="#E11D48",
            badge="Mục 1.5 / 2.2-2.5",
            badge_color="#E11D48",
            slide_note="Slide: Hình thái & Phân vùng",
        )

        # Arrows
        draw_arrow(2.84, 3.7, 3.3, 3.7)
        draw_arrow(6.34, 4.1, 6.9, 4.76, color="#B45309", rad=-0.08)
        draw_arrow(6.34, 3.3, 6.9, 2.38, color="#6D28D9", rad=0.08)
        draw_arrow(9.81, 4.78, 10.17, 4.78, color="#B45309")
        draw_arrow(9.81, 2.38, 10.17, 2.38, color="#6D28D9")
        draw_arrow(12.64, 4.76, 13.15, 4.05, color="#B45309", rad=-0.08)
        draw_arrow(12.64, 2.38, 13.15, 3.35, color="#6D28D9", rad=0.08)

        # Footer evaluation bar
        footer = FancyBboxPatch(
            (0.35, 0.25),
            15.8,
            0.55,
            boxstyle="round,pad=0.03,rounding_size=0.12",
            linewidth=1.0,
            edgecolor="#BCCCDC",
            facecolor="#F0F4F8",
            zorder=1,
        )
        ax.add_patch(footer)
        ax.text(
            8.25,
            0.525,
            "Chuẩn đầu ra bắt buộc (YeuCau_DoAn_XuLyAnh.pdf):  Dataset đủ 43 lớp & ảnh minh họa  |  2 bảng so sánh (Mô hình & Preprocessing)  |  Demo Ảnh/Video/Camera  |  Báo cáo 8 phần, ≥ 40 trang, Pseudo-code & TLTK IEEE",
            ha="center",
            va="center",
            fontsize=7.9,
            color="#334E68",
            fontweight="bold",
        )

        plt.tight_layout(pad=0.4)
        fig.savefig(out_path, dpi=300, facecolor="#FFFFFF", bbox_inches="tight")
        plt.close(fig)
        return out_path

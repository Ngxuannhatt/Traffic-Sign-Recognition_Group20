"""Sinh ảnh giả lập điều kiện xấu từ tập Test (Mục 2.5 — Thành viên A)."""


class CorruptionGenerator:
    """Tạo nhiễu Gaussian, Salt & Pepper, mờ (blur), thiếu sáng và xoay góc."""

    def add_gaussian_noise(self, image, sigma: float = 15.0):
        """Thêm nhiễu Gaussian."""
        raise NotImplementedError

    def add_salt_and_pepper(self, image, amount: float = 0.02):
        """Thêm nhiễu muối tiêu."""
        raise NotImplementedError

    def add_motion_blur(self, image, kernel_size: int = 5):
        """Làm mờ chuyển động."""
        raise NotImplementedError

    def adjust_brightness(self, image, factor: float = 0.5):
        """Giảm/tăng độ sáng để giả lập điều kiện thiếu sáng hoặc chói."""
        raise NotImplementedError

    def rotate(self, image, angle_deg: float = 15.0):
        """Xoay ảnh giả lập góc chụp lệch."""
        raise NotImplementedError

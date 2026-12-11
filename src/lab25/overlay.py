"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import ImageDraw, ImageFont

from .io_utils import load_image

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    return [round(coordinate * size / 1000) for coordinate, size in zip(box, (img_w, img_h, img_w, img_h))]


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    image = load_image(image_path)
    draw = ImageDraw.Draw(image)
    font = ImageFont.load_default()
    width = max(3, round(min(image.size) / 200))

    # Nét gold dày hơn để vẫn thấy cả hai màu khi hai box trùng nhau.
    for box, label, color, stroke in (
        (gold_box, "GOLD", GOLD_COLOR, width * 2),
        (pred_box, "PRED", PRED_COLOR, width),
    ):
        if box is None:
            continue
        left, top, right, bottom = norm1000_to_pixels(box, *image.size)
        right = min(right, image.width - 1)
        bottom = min(bottom, image.height - 1)
        left, top = min(left, right), min(top, bottom)
        draw.rectangle((left, top, right, bottom), outline=color, width=stroke)

        _, text_top, _, text_bottom = draw.textbbox((0, 0), label, font=font)
        text_height = text_bottom - text_top
        label_top = top - text_height - 2 if label == "GOLD" else bottom + 2
        label_top = max(0, min(label_top, image.height - text_height))
        draw.text((left, label_top - text_top), label, font=font, fill=color, stroke_width=1, stroke_fill="black")

    if caption:
        padding = 4
        _, _, right, bottom = draw.textbbox((padding, padding), caption, font=font)
        draw.rectangle((0, 0, right + padding, bottom + padding), fill="black")
        draw.text((padding, padding), caption, font=font, fill="white")

    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(out_path, format="PNG")
    return out_path

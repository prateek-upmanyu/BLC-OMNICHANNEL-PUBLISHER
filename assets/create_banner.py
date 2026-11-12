# -*- coding: utf-8 -*-
"""
Pixel-Perfect, Executive-Grade BLC Banners (Vertical & Landscape).
Uses authentic BLC brand assets:
- Hanging phones (100% transparent PNG)
- Diagonal phone receiver watermark (100% transparent feathered mask)
- Crisp white BLC logo icon
- Symmetrical typography spacing and high-contrast styling
"""

import os
import textwrap
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_PATH = os.path.join(BASE_DIR, "template.jpg")
PHONES_CLEAN_PATH = os.path.join(BASE_DIR, "phones_clean.png")
BLC_CLEAN_PATH = os.path.join(BASE_DIR, "blc_clean.png")
WATERMARK_MASK_PATH = os.path.join(BASE_DIR, "phone_watermark_mask.png")

def get_font(size, bold=True):
    candidates = [
        "C:\\Windows\\Fonts\\segoeuib.ttf" if bold else "C:\\Windows\\Fonts\\segoeui.ttf",
        "C:\\Windows\\Fonts\\arialbd.ttf" if bold else "C:\\Windows\\Fonts\\arial.ttf",
    ]
    for c in candidates:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except Exception:
                pass
    return ImageFont.load_default()

def render_vertical(output_path="assets/blc_vertical_banner.jpg"):
    """
    Renders on template.jpg (737 x 1024) with pristine vertical hierarchy,
    generous line-height, and ample margin above the BLC logo.
    """
    img = Image.open(TEMPLATE_PATH).convert("RGB")
    draw = ImageDraw.Draw(img)
    W, H = img.size

    font_tag = get_font(15, bold=True)
    font_title = get_font(32, bold=True)
    font_body = get_font(19, bold=False)
    font_take = get_font(17, bold=True)
    font_cta = get_font(14, bold=True)

    # 1. Top Category Tag (Clean light blue)
    tag_text = "B2B SALES PLAYBOOK  •  BULK LEADS CALLER"
    tb = draw.textbbox((0, 0), tag_text, font=font_tag)
    tw = tb[2] - tb[0]
    draw.text(((W - tw) // 2, 270), tag_text, font=font_tag, fill=(147, 197, 253))

    # 2. Main Title (High contrast bold white)
    title_text = "The High-Velocity Outbound Engine"
    tb = draw.textbbox((0, 0), title_text, font=font_title)
    tw = tb[2] - tb[0]
    draw.text(((W - tw) // 2, 312), title_text, font=font_title, fill=(255, 255, 255))

    # 3. Body Text (Generous line height, perfectly centered)
    body_text = (
        "Replace slow manual copy-pasting with instant mobile carrier dialing. "
        "Load your Excel or CSV lead list directly and connect with 100+ prospects daily "
        "with crystal-clear audio and zero latency."
    )
    blines = textwrap.wrap(body_text, width=34)
    by = 385
    for line in blines:
        bb = draw.textbbox((0, 0), line, font=font_body)
        w = bb[2] - bb[0]
        draw.text(((W - w) // 2, by), line, font=font_body, fill=(226, 232, 240))
        by += 30

    # 4. Key Takeaway (Contrasting lighter blue)
    takeaway = "KEY TAKEAWAY: High dialing tempo and native phone carrier lines deliver 4x higher live conversations."
    klines = textwrap.wrap(takeaway, width=34)
    ky = by + 28
    for line in klines:
        bb = draw.textbbox((0, 0), line, font=font_take)
        w = bb[2] - bb[0]
        draw.text(((W - w) // 2, ky), line, font=font_take, fill=(191, 219, 254))
        ky += 26

    # 5. Clean, Minimalist CTA Pill (Comfortable 70px breathing room above logo)
    cta_text = "Get it on Google Play Store  •  Free Download"
    cb = draw.textbbox((0, 0), cta_text, font=font_cta)
    cw = cb[2] - cb[0]
    cx = (W - cw) // 2
    cy = ky + 35

    draw.rounded_rectangle(
        [(cx - 20, cy - 8), (cx + cw + 20, cy + 28)],
        radius=14,
        fill=(24, 32, 68),
        outline=(56, 189, 248),
        width=1
    )
    draw.text((cx, cy), cta_text, font=font_cta, fill=(56, 189, 248))

    img.save(output_path, "JPEG", quality=98)
    print(f"Vertical banner rendered cleanly at {output_path}")


def render_landscape(output_path="assets/blc_landscape_banner.png"):
    """
    Renders 1200x630 landscape master banner with balanced executive SaaS layout:
    Uses transparent hanging phones (zero box borders) and clean vectors.
    """
    W, H = 1200, 630
    
    # 1. Subtle elegant gradient from deep navy to rich brand indigo
    canvas = Image.new("RGBA", (W, H), (25, 32, 68, 255))
    draw = ImageDraw.Draw(canvas)
    for y in range(H):
        r = int(22 + (7 * (y / H)))
        g = int(29 + (8 * (y / H)))
        b = int(62 + (16 * (y / H)))
        draw.line([(0, y), (W, y)], fill=(r, g, b))

    # 2. Paste authentic diagonal curved phone receiver watermark on right side
    if os.path.exists(WATERMARK_MASK_PATH):
        wm_mask = Image.open(WATERMARK_MASK_PATH).convert("RGBA")
        # Resize to fit landscape height nicely (e.g. 480 x 620)
        wm_mask = wm_mask.resize((480, 620), Image.Resampling.LANCZOS)
        
        # Colorize mask with brand subtle watermark color (38, 48, 96)
        r_c, g_c, b_c = (38, 48, 96)
        wm_colored = Image.new("RGBA", wm_mask.size)
        datas = wm_mask.getdata()
        new_d = []
        for item in datas:
            # item[3] is the alpha from the mask
            new_d.append((r_c, g_c, b_c, int(item[3] * 0.75)))
        wm_colored.putdata(new_d)
        
        # Paste watermark on right side
        canvas.paste(wm_colored, (W - 520, 20), wm_colored)

    # 3. Paste 100% transparent hanging phones at top-right
    if os.path.exists(PHONES_CLEAN_PATH):
        phones = Image.open(PHONES_CLEAN_PATH).convert("RGBA")
        canvas.paste(phones, (W - phones.size[0] - 55, 0), phones)

    # 4. Top cyan accent line across full width
    draw.line([(0, 0), (W, 0)], fill=(56, 189, 248), width=3)

    # Fonts
    font_tag = get_font(14, bold=True)
    font_title = get_font(42, bold=True)
    font_sub = get_font(20, bold=False)
    font_feature = get_font(17, bold=False)
    font_cta = get_font(15, bold=True)
    font_logo_title = get_font(21, bold=True)
    font_logo_sub = get_font(13, bold=False)

    # Content Left Alignment Anchor
    left_x = 85

    # 1. Category Tag Pill
    tag_label = "OFFICIAL B2B SALES & OUTBOUND PUBLICATION"
    tb = draw.textbbox((0, 0), tag_label, font=font_tag)
    tw = tb[2] - tb[0]
    draw.rounded_rectangle(
        [(left_x, 58), (left_x + tw + 24, 88)],
        radius=8,
        fill=(32, 42, 84),
        outline=(59, 130, 246),
        width=1
    )
    draw.text((left_x + 12, 65), tag_label, font=font_tag, fill=(147, 197, 253))

    # 2. Hero Headline
    draw.text((left_x, 110), "BULK LEADS CALLER", font=font_title, fill=(255, 255, 255))
    
    # Cyan accent bar
    draw.line([(left_x, 168), (left_x + 140, 168)], fill=(56, 189, 248), width=3)

    # 3. Subheadline
    sub = "High-Velocity Outbound Telephony & B2B Sales Frameworks"
    draw.text((left_x, 186), sub, font=font_sub, fill=(203, 213, 225))

    # 4. Feature Highlights (Clean bullet dots and high contrast)
    features = [
        "Dial 100+ Leads Daily directly from Excel & CSV Sheets",
        "Native Carrier Calling with Zero Audio Latency",
        "Instant One-Tap Logging with Zero Manual Data Entry"
    ]
    fy = 246
    for feat in features:
        draw.ellipse([(left_x, fy + 5), (left_x + 9, fy + 14)], fill=(56, 189, 248))
        draw.text((left_x + 24, fy), feat, font=font_feature, fill=(226, 232, 240))
        fy += 34

    # 5. Google Play Store CTA Pill
    cta_str = "Get it on Google Play Store  •  Free Download"
    cb = draw.textbbox((0, 0), cta_str, font=font_cta)
    cw = cb[2] - cb[0]
    cta_y = 378
    draw.rounded_rectangle(
        [(left_x, cta_y), (left_x + cw + 36, cta_y + 44)],
        radius=12,
        fill=(24, 34, 74),
        outline=(56, 189, 248),
        width=1
    )
    draw.text((left_x + 18, cta_y + 13), cta_str, font=font_cta, fill=(56, 189, 248))

    # 6. Clean White BLC Logo at Bottom Left
    if os.path.exists(BLC_CLEAN_PATH):
        blc_icon = Image.open(BLC_CLEAN_PATH).convert("RGBA")
        logo_y = 485
        canvas.paste(blc_icon, (left_x, logo_y), blc_icon)
        draw.text((left_x + blc_icon.size[0] + 16, logo_y + 12), "BULK LEADS CALLER", font=font_logo_title, fill=(255, 255, 255))
        draw.text((left_x + blc_icon.size[0] + 16, logo_y + 40), "Sales Calls Simplified  •  Official Publication", font=font_logo_sub, fill=(148, 163, 184))

    canvas.convert("RGB").save(output_path, "PNG", quality=98)
    print(f"Landscape banner rendered cleanly at {output_path}")

if __name__ == "__main__":
    render_vertical("assets/blc_vertical_banner.jpg")
    render_landscape("assets/blc_landscape_banner.png")

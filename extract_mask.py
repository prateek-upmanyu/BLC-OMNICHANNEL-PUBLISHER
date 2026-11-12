# -*- coding: utf-8 -*-
from PIL import Image

template = Image.open("C:/Users/khadk/Documents/antigravity/BLC-OMNICHANNEL-PUBLISHER/assets/template.jpg").convert("RGB")
# Sample background color at (30, 30):
bg = template.getpixel((30, 30))

# Crop the watermark region from template (x: 100 to 650, y: 100 to 800)
crop = template.crop((100, 100, 660, 820))
w, h = crop.size
mask = Image.new("RGBA", (w, h))

for x in range(w):
    for y in range(h):
        r, g, b = crop.getpixel((x, y))
        # The watermark phone is distinctly brighter in blue/green than the dark background
        diff = (r - bg[0]) + (g - bg[1]) + (b - bg[2])
        if diff > 18:  # Phone watermark pixel!
            # Smooth alpha based on brightness
            alpha = min(255, int(diff * 4.5))
            mask.putpixel((x, y), (255, 255, 255, alpha))
        else:
            mask.putpixel((x, y), (0, 0, 0, 0))

mask.save("C:/Users/khadk/Documents/antigravity/BLC-OMNICHANNEL-PUBLISHER/assets/phone_watermark_mask.png")
print("Extracted exact curved phone watermark mask!")

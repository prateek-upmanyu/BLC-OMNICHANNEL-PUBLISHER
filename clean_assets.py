# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFilter

TEMPLATE_PATH = "C:/Users/khadk/Documents/antigravity/BLC-OMNICHANNEL-PUBLISHER/assets/template.jpg"
template = Image.open(TEMPLATE_PATH).convert("RGBA")

# Extract hanging phones and make background 100% transparent
phones_crop = template.crop((465, 0, 715, 160))
datas = phones_crop.getdata()
new_data = []
for item in datas:
    # If pixel is near white (the phone and strings), keep it opaque
    if item[0] > 180 and item[1] > 180 and item[2] > 180:
        new_data.append((255, 255, 255, 255))
    else:
        new_data.append((0, 0, 0, 0)) # fully transparent
phones_clean = Image.new("RGBA", phones_crop.size)
phones_clean.putdata(new_data)
phones_clean.save("C:/Users/khadk/Documents/antigravity/BLC-OMNICHANNEL-PUBLISHER/assets/phones_clean.png")

# Extract BLC white box cleanly without any background
blc_crop = template.crop((226, 868, 305, 946))
blc_crop.save("C:/Users/khadk/Documents/antigravity/BLC-OMNICHANNEL-PUBLISHER/assets/blc_clean.png")

print("Assets cleaned successfully!")

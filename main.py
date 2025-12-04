import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from PIL import Image

source_img = Image.open("image.jpg").convert("RGB")

channel_r, channel_g, channel_b = source_img.split()

r_crop_left = channel_r.crop((90, 0, channel_r.width, channel_r.height))
r_crop_center = channel_r.crop((45, 0, channel_r.width - 45, channel_r.height))
r_final = Image.blend(r_crop_left, r_crop_center, 0.5)

b_crop_right = channel_b.crop((0, 0, channel_b.width - 90, channel_b.height))
b_crop_center = channel_b.crop((45, 0, channel_b.width - 45, channel_b.height))
b_final = Image.blend(b_crop_right, b_crop_center, 0.5)

g_final = channel_g.crop((45, 0, channel_g.width - 45, channel_g.height))

merged_img = Image.merge("RGB", (r_final, g_final, b_final))

thumbnail = merged_img.copy()
thumbnail.thumbnail((80, 80))
thumbnail.save("edited_image.jpg")
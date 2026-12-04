import os
from PIL import Image, ImageDraw, ImageFont
import aiohttp
from config import Config

async def generate_thumbnail(title, duration, user_name, video_id):
    # 1. Base image download karo
    base_path = f"cache/{video_id}_base.jpg"
    os.makedirs("cache", exist_ok=True)
    async with aiohttp.ClientSession() as session:
        async with session.get(Config.THUMB_URL) as resp:
            with open(base_path, "wb") as f:
                f.write(await resp.read())

    # 2. Image edit karo
    img = Image.open(base_path).convert("RGBA")
    draw = ImageDraw.Draw(img)
    
    # Font (default use kar rahe hain, Railway mein system font)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
        font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
    except:
        font = ImageFont.load_default()
        font_small = ImageFont.load_default()

    # Text likho
    draw.text((50, 50), f"🎵 {title}", fill="white", font=font, stroke_width=2, stroke_fill="black")
    draw.text((50, 100), f"⏱ {duration}", fill="white", font=font_small, stroke_width=2, stroke_fill="black")
    draw.text((50, 150), f"👤 {user_name}", fill="white", font=font_small, stroke_width=2, stroke_fill="black")
    
    out_path = f"cache/{video_id}_thumb.jpg"
    img.save(out_path)
    return out_path

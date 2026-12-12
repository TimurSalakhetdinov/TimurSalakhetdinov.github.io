"""Recreate profile and thesis covers. Requires Pillow and macOS Arial fonts."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
root = Path(__file__).resolve().parents[2]
regular = '/System/Library/Fonts/Supplemental/Arial.ttf'
bold = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
im = Image.open(root / 'images/og-cover-v7.jpg').convert('RGB')
d = ImageDraw.Draw(im)
d.rectangle((150, 810, 1515, 940), fill='#f4f4f0')
d.text((156, 833), 'Data Analyst · BI, Forecasting & Applied AI', font=ImageFont.truetype(regular, 51), fill='#34383d')
im.save(root / 'images/og-cover-v9.jpg', quality=95)

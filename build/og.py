# Makes the 1200x630 social preview image from the project photos.
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageOps
img_dir, out = sys.argv[1], sys.argv[2]
W, H = 1200, 630
bg = Image.new('RGB', (W, H), '#f6f5f1'); d = ImageDraw.Draw(bg)
for x in range(0, W, 28): d.line([(x, 0), (x, H)], fill='#e6ebe8')
for y in range(0, H, 28): d.line([(0, y), (W, y)], fill='#e6ebe8')
F = '/usr/share/fonts/truetype/dejavu/'
big = ImageFont.truetype(F + 'DejaVuSans-Bold.ttf', 72)
mid = ImageFont.truetype(F + 'DejaVuSans.ttf', 32)
mono = ImageFont.truetype(F + 'DejaVuSansMono-Bold.ttf', 22)
def tile(name, box):
    im = Image.open(os.path.join(img_dir, name + '.jpg')).convert('RGB')
    im = ImageOps.fit(im, (box[2] - box[0], box[3] - box[1]))
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, *im.size], 18, fill=255)
    bg.paste(im, box[:2], m)
tile('calibration-3', (700, 50, 940, 300)); tile('headphone-3', (960, 50, 1150, 300))
tile('coil-3', (700, 320, 900, 580)); tile('pliers-2', (920, 320, 1150, 580))
d.rounded_rectangle([60, 70, 112, 122], 12, fill='#0a6b66')
d.ellipse([72, 82, 100, 110], outline='white', width=4); d.ellipse([92, 76, 104, 88], fill='white')
d.text((130, 82), 'OMNIOTICS', font=mono, fill='#0a6b66')
d.text((60, 200), 'Steven', font=big, fill='#16181b'); d.text((60, 285), 'Johnson', font=big, fill='#16181b')
d.text((60, 395), 'Mechanical and systems engineer', font=mid, fill='#3b4047')
d.text((60, 440), 'Machine, fixture and product design', font=mid, fill='#565b63')
d.text((60, 530), 'OMNIOTICS.COM', font=mono, fill='#565b63')
bg.save(out, 'JPEG', quality=88, optimize=True)

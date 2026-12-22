# Copies the portfolio photos into the site as optimized JPEGs (full + card size).
import sys, os
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
M = {
 'calibration-1':'i-007','calibration-2':'i-008','calibration-3':'i-009',
 'headphone-1':'i-010','headphone-2':'i-011','headphone-3':'i-012',
 'pliers-1':'i-020','pliers-2':'i-021',
 'coil-1':'i-022','coil-2':'i-023','coil-3':'i-024',
 'coin-1':'i-032','coin-2':'i-034','coin-3':'i-033',
 'guarding-1':'i-035','guarding-2':'i-036','guarding-3':'i-037',
}
os.makedirs(dst, exist_ok=True)
for name, s in M.items():
    im = Image.open(os.path.join(src, s + '.png')).convert('RGB')
    im.save(os.path.join(dst, name + '.jpg'), 'JPEG', quality=84, optimize=True, progressive=True)
    t = im.copy(); t.thumbnail((720, 720))
    t.save(os.path.join(dst, name + '-sm.jpg'), 'JPEG', quality=80, optimize=True, progressive=True)
    print(name, im.size)

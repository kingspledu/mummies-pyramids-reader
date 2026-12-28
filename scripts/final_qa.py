import os
import json
import numpy as np
from PIL import Image, ImageDraw

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\mummies-pyramids-reader'
DATA_DIR = os.path.join(PROJ, 'data')
SCENES_DIR = os.path.join(PROJ, 'assets', 'scenes')
CONS_DIR = os.path.join(PROJ, 'assets', 'consistency')
QA_OUT = os.path.join(
    r'C:\Users\고보민\.gemini\antigravity\brain\1c89d56b-fde0-43a4-933c-78a628c3bcd7\scratch',
    'mummies_final_scenes_qa.jpg'
)
os.makedirs(os.path.dirname(QA_OUT), exist_ok=True)


def run_qa():
    with open(os.path.join(DATA_DIR, 'scenes.json'), 'r', encoding='utf-8') as f:
        scenes = json.load(f)['scenes']

    missing = []
    wrong_size = []
    white_bleed = []
    dup_angles = []
    prev_angle = None

    for idx, sc in enumerate(scenes):
        sid = sc['scene_id']
        ang = sc.get('camera_angle')
        if prev_angle is not None and ang == prev_angle:
            dup_angles.append((sid, ang))
        prev_angle = ang

        p = os.path.join(SCENES_DIR, f'{sid}.jpg')
        if not os.path.exists(p) or os.path.getsize(p) < 8000:
            missing.append(sid)
            continue
        im = Image.open(p).convert('RGB')
        if im.size != (640, 640):
            wrong_size.append((sid, im.size))
        arr = np.array(im)
        gray = arr.mean(axis=2)
        # Check extreme white bleed along outer 4px edges (pure white > 96%)
        top_w = (gray[:4, :] > 248).mean()
        bot_w = (gray[-4:, :] > 248).mean()
        left_w = (gray[:, :4] > 248).mean()
        right_w = (gray[:, -4:] > 248).mean()
        if max(top_w, bot_w, left_w, right_w) > 0.96:
            white_bleed.append((sid, round(float(max(top_w, bot_w, left_w, right_w)), 3)))

    # Check index.html manifest reference
    with open(os.path.join(PROJ, 'index.html'), 'r', encoding='utf-8') as f:
        idx_html = f.read()
    has_manifest = 'data/illustrations_manifest.js?v=596' in idx_html

    # Build 24-scene evenly spaced visual QA contact sheet (6 cols x 4 rows)
    n = len(scenes)
    sample_indices = [int(i * (n - 1) / 23) for i in range(24)]
    tile = 320
    cols, rows = 6, 4
    sheet = Image.new('RGB', (cols * tile, rows * (tile + 24)), (24, 24, 28))
    draw = ImageDraw.Draw(sheet)
    for k, si in enumerate(sample_indices):
        sid = scenes[si]['scene_id']
        p = os.path.join(SCENES_DIR, f'{sid}.jpg')
        if os.path.exists(p):
            im = Image.open(p).convert('RGB').resize((tile, tile), Image.Resampling.LANCZOS)
            r, c = divmod(k, cols)
            x, y = c * tile, r * (tile + 24)
            sheet.paste(im, (x, y))
            label = f"{sid} | {scenes[si].get('camera_angle', '')[:26]}"
            draw.text((x + 6, y + tile + 4), label, fill=(235, 225, 200))
    sheet.save(QA_OUT, 'JPEG', quality=88, optimize=True)

    print(f"Total scenes: {len(scenes)}")
    print(f"Missing/tiny: {len(missing)} {missing[:10]}")
    print(f"Wrong size (!=640x640): {len(wrong_size)} {wrong_size[:10]}")
    print(f"Consecutive duplicate camera angles: {len(dup_angles)} {dup_angles[:10]}")
    print(f"Edge white bleed (>96%): {len(white_bleed)} {white_bleed[:10]}")
    print(f"index.html manifest ref intact: {has_manifest}")
    print(f"Visual QA sheet saved: {QA_OUT}")


if __name__ == '__main__':
    run_qa()

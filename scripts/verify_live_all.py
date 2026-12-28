import json
import os
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = 'https://kingspledu.github.io/mummies-pyramids-reader'
PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\mummies-pyramids-reader'


def check_url(url):
    req = urllib.request.Request(url, method='HEAD', headers={'User-Agent': 'MummiesLiveQA/1.0'})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return url, r.status, int(r.headers.get('Content-Length', 0))
    except Exception as e:
        return url, getattr(e, 'code', str(e)), 0


def main():
    # 1. Core HTML & JS pages
    core_pages = [
        f'{BASE}/',
        f'{BASE}/index.html',
        f'{BASE}/consistency.html',
        f'{BASE}/hub.html',
        f'{BASE}/data/illustrations_manifest.js?v=596',
        f'{BASE}/data/reader_bundle.js?v=596',
        f'{BASE}/data/vocab_dict.js?v=596',
        f'{BASE}/docs/flow_pipeline_v4.md',
    ]
    print('=== Core Pages & Data ===')
    core_bad = []
    for u in core_pages:
        url, st, sz = check_url(u)
        print(f'  [{st}] {url} ({sz} B)')
        if st != 200:
            core_bad.append((url, st))

    # Verify index.html references data/illustrations_manifest.js?v=596
    with urllib.request.urlopen(f'{BASE}/index.html', timeout=15) as r:
        html = r.read().decode('utf-8', errors='replace')
    assert 'data/illustrations_manifest.js?v=596' in html, 'index.html missing manifest ref!'
    print('  [OK] index.html verified live manifest ref: data/illustrations_manifest.js?v=596')

    # 2. All 596 scenes
    with open(os.path.join(PROJ, 'data', 'scenes.json'), 'r', encoding='utf-8') as f:
        scenes = json.load(f)['scenes']
    scene_urls = [f"{BASE}/assets/scenes/{sc['scene_id']}.jpg" for sc in scenes]

    # 3. All 46 consistency sheets (characters 24 + lineups 2 + backgrounds 20)
    cons_urls = []
    for sub in ('characters', 'lineups', 'backgrounds'):
        d = os.path.join(PROJ, 'assets', sub)
        for fn in sorted(f for f in os.listdir(d) if f.endswith('.jpg')):
            cons_urls.append(f"{BASE}/assets/{sub}/{fn}")

    all_imgs = scene_urls + cons_urls
    ok, bad = 0, []
    with ThreadPoolExecutor(max_workers=24) as ex:
        futs = [ex.submit(check_url, u) for u in all_imgs]
        for fut in as_completed(futs):
            url, st, sz = fut.result()
            if st == 200 and sz > 5000:
                ok += 1
            else:
                bad.append((url, st, sz))

    print(f'=== Live Image Verification ===')
    print(f'Scenes expected: {len(scene_urls)}, Consistency expected: {len(cons_urls)}, Total: {len(all_imgs)}')
    print(f'HTTP 200 OK (>5KB): {ok}/{len(all_imgs)}')
    if bad:
        print(f'FAILED ({len(bad)}):', bad[:15])
    if core_bad or bad:
        raise SystemExit(1)
    print('ALL LIVE CHECKS PASSED 100%!')


if __name__ == '__main__':
    main()

import os
import json

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\mummies-pyramids-reader'
DATA_DIR = os.path.join(PROJ, 'data')

with open(os.path.join(DATA_DIR, 'book_text.json'), 'r', encoding='utf-8') as f:
    book = json.load(f)
with open(os.path.join(DATA_DIR, 'scenes.json'), 'r', encoding='utf-8') as f:
    scenes = json.load(f)['scenes']

# Map chapters as logical pages (1..13) for clean Page/Scroll/Landscape sync
pages = []
toc = []
for ch in book['chapters']:
    ci = ch['chapter_index']
    toc.append({"title": ch['title'], "page": ci})
    pages.append({
        'book_page': ci,
        'chapter': ch['title'],
        'headings': [ch['title']],
        'body_paragraphs': ch['paragraphs'],
        'sidebars': [],
        'captions': [],
    })

# Add book_page = chapter_index to scenes for seamless mode sync
for sc in scenes:
    sc['book_page'] = sc['chapter_index']

with open(os.path.join(DATA_DIR, 'reader_bundle.js'), 'w', encoding='utf-8') as f:
    f.write('window.READER_DATA = ' + json.dumps({
        'title': 'Mummies and Pyramids',
        'subtitle': 'Magic Tree House Fact Tracker (115p · 596 Scenes)',
        'toc': toc,
        'pages': pages,
        'scenes': scenes,
    }, ensure_ascii=False) + ';\n')

vocab = {
    "mummy": ["미라 (부패하지 않도록 방부 처리해 아마포로 감싼 고대 시신)", "MUM-ee"],
    "mummies": ["미라들", "MUM-eez"],
    "pyramid": ["피라미드 (고대 이집트 파라오의 거대한 사각뿔 석조 무덤)", "PEER-uh-mid"],
    "pyramids": ["피라미드들", "PEER-uh-midz"],
    "pharaoh": ["파라오 (고대 이집트의 왕, 신처럼 숭배받던 통치자)", "FAIR-oh"],
    "pharaohs": ["파라오들", "FAIR-ohz"],
    "nile": ["나일강 (고대 이집트 문명을 키운 세계에서 가장 긴 강)", "nyle"],
    "hieroglyphs": ["상형문자 (그림과 기호로 이루어진 고대 이집트 문자)", "HYE-ruh-glifs"],
    "hieroglyphics": ["상형문자 체계", "hye-ruh-GLIF-iks"],
    "papyrus": ["파피루스 (나일강 갈대로 만든 고대 이집트의 종이)", "puh-PYE-rus"],
    "scribe": ["서기관 (상형문자를 읽고 쓰는 전문 기록관)", "skrybe"],
    "scribes": ["서기관들", "skrybz"],
    "rosetta": ["로제타석 (상형문자 해독의 열쇠가 된 고대 비석)", "roh-ZET-uh"],
    "afterlife": ["사후 세계 (죽은 뒤 영혼이 영원히 살아가는 세상)", "AF-ter-lyfe"],
    "embalmer": ["방부사 (시신을 미라로 만드는 전문 사제)", "im-BAH-mer"],
    "embalmers": ["방부사들", "im-BAH-merz"],
    "natron": ["나트론 (미라의 수분을 빼는 데 쓰인 천연 소금 광물)", "NAY-trun"],
    "canopic": ["카노푸스 단지 (미라의 장기를 보관하던 4개의 신성한 항아리)", "kuh-NOP-ik"],
    "sarcophagus": ["석관 (미라 관을 안에 모시던 거대한 돌관)", "sar-KOF-uh-gus"],
    "linen": ["아마포, 리넨 (고대 이집트 의복과 미라 붕대에 쓰인 시원한 천)", "LIN-in"],
    "amulet": ["부적 (사후 세계에서 영혼을 지켜준다고 믿은 작은 장신구)", "AM-yoo-lit"],
    "amulets": ["부적들", "AM-yoo-lits"],
    "scarab": ["스카라베 (재생과 영생을 상징하는 쇠똥구리 모양 부적)", "SKAIR-ub"],
    "anubis": ["아누비스 (자칼 머리를 한 미라 제작과 저승의 신)", "uh-NOO-bis"],
    "osiris": ["오시리스 (사후 세계와 부활을 다스리는 신)", "oh-SYE-ris"],
    "ra": ["라 (고대 이집트의 위대한 태양신)", "rah"],
    "sphinx": ["스핑크스 (사자의 몸과 파라오의 얼굴을 한 거대 석상)", "sfinks"],
    "saqqara": ["사카라 (최초의 계단식 피라미드가 세워진 고대 묘지)", "suh-KAR-uh"],
    "giza": ["기자 (쿠푸 대피라미드와 스핑크스가 있는 이집트 고원)", "GEE-zuh"],
    "khufu": ["쿠푸 왕 (기자 대피라미드를 세운 고왕국 파라오)", "KOO-foo"],
    "imhotep": ["임호텝 (최초의 석조 계단식 피라미드를 설계한 대건축가)", "im-HOH-tep"],
    "limestone": ["석회암 (피라미드를 쌓는 데 쓰인 단단한 밝은 돌)", "LYME-stohn"],
    "quarry": ["채석장 (피라미드용 돌을 캐내던 곳)", "KWOR-ee"],
    "sledge": ["나무 썰매 (거대한 석회암 블록을 끌던 운반 도구)", "slej"],
    "tomb": ["무덤, 묘실", "toom"],
    "tombs": ["무덤들, 묘실들", "toomz"],
    "tutankhamun": ["투탕카멘 (1922년 온전한 황금 무덤이 발견된 소년 파라오)", "too-tahn-KAH-mun"],
    "archaeologist": ["고고학자 (유적과 유물을 발굴해 고대 역사를 연구하는 학자)", "ar-kee-OL-uh-jist"],
    "archaeologists": ["고고학자들", "ar-kee-OL-uh-jists"],
    "civilization": ["문명 (문자·도시·예술·과학이 발달한 사회)", "siv-uh-lih-ZAY-shun"],
    "kohl": ["콜 (햇빛을 막고 눈을 보호하던 고대 이집트 검은 눈화장)", "kohl"],
    "mudbrick": ["흙벽돌 (나일강 진흙과 짚을 섞어 햇볕에 말린 건축 벽돌)", "MUD-brik"],
    "temple": ["신전 (신에게 제사를 지내던 거대한 돌 건물)", "TEM-pul"],
    "shrine": ["성소, 황금 감실 (석관을 감싸던 도금 나무 사당)", "shryne"],
    "chariot": ["전차 (말이 끄는 두 바퀴 왕실 마차)", "CHAIR-ee-ut"],
    "funeral": ["장례식", "FYOO-ner-ul"],
    "mystery": ["수수께끼, 신비", "MIS-ter-ee"],
}

with open(os.path.join(DATA_DIR, 'vocab_dict.js'), 'w', encoding='utf-8') as f:
    f.write('window.VOCAB_DICT = ' + json.dumps(vocab, ensure_ascii=False) + ';\n')

# Also build clean index.html for Mummies and Pyramids (NO blind string replace!)
src_html = r'C:\Users\고보민\.gemini\antigravity\scratch\pirates-reader\index.html'
dst_html = os.path.join(PROJ, 'index.html')
s = open(src_html, encoding='utf-8').read()
s = s.replace('Pirates — Original Text Reader (pp. 1–113)', 'Mummies and Pyramids — Original Text Reader (115p · 596 Scenes)')
s = s.replace('🏴‍☠️ Pirates', '🏺 Mummies &amp; Pyramids')
s = s.replace('Scene 1 / 500', f'Scene 1 / {len(scenes)}')
s = s.replace('pp. 1–113 · 뒤바뀐 스캔 30쪽·회전 13쪽 복원 완료', '전권 115쪽 검증 텍스트 · 596장면 1:1 전면 재제작')
s = s.replace('예: Blackbeard, sloop, doubloons, buccaneer', '예: pharaoh, pyramid, natron, Tutankhamun, hieroglyphs')
s = s.replace('<button class="tb-btn" id="scanBtn">📄 스캔 대조</button>', '')
s = s.replace("document.getElementById('scanBtn').onclick = () => {", "if (document.getElementById('scanBtn')) document.getElementById('scanBtn').onclick = () => {")
s = s.replace('?v=500', '?v=596').replace('?v=501', '?v=596')
s = s.replace('Math.min(113,', 'Math.min(13,').replace('Page ${p.book_page} / 113', 'Chapter ${p.book_page} / 13').replace('state.pageNum < 113', 'state.pageNum < 13')
s = s.replace('p.book_page >= 10 && p.book_page <= 105', 'p.book_page >= 2 && p.book_page <= 12')
s = s.replace("localStorage.getItem('pr_page') || '10'", "localStorage.getItem('mp_page') || '2'")
s = s.replace("'pr_", "'mp_")
s = s.replace('#1b5e7a', '#9e6b21').replace('#4aa3c8', '#d9a441').replace('27, 94, 122', '158, 107, 33').replace('74, 163, 200', '217, 164, 65')
s = s.replace('PDF p.${p.pdf_page}', 'Chapter ${p.book_page}').replace('${p.swapped ? \'<span class="swap-pill">좌우 보정됨</span>\' : \'\'}', '')
s = s.replace("PDF p.${p.pdf_page}${p.swapped ? ' · 보정됨' : ''}", 'Chapter ${p.book_page}')
s = s.replace('<img class="scan-img" style="max-width:440px;margin:14px auto;display:block;" src="${p.scan}" alt="Book page ${p.book_page}" />', '')
assert 'data/illustrations_manifest.js?v=596' in s, "Manifest script tag check failed!"
open(dst_html, 'w', encoding='utf-8').write(s)

print(f"Built Mummies reader_bundle.js ({len(pages)} chapters, {len(scenes)} scenes), vocab_dict.js ({len(vocab)} entries), and verified index.html!")

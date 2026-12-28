import os
import re
import json
from bs4 import BeautifulSoup

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\mummies-pyramids-reader'
DATA_DIR = os.path.join(PROJ, 'data')
RAW_HTML = os.path.join(DATA_DIR, 'source_raw.html')

with open(RAW_HTML, 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

# Peek at one p.story-text.numbered raw HTML
sample_p = soup.select_one('#chapter-003 p.story-text.numbered')
print("SAMPLE RAW HTML:", str(sample_p)[:500])

chapters_out = []
all_sentences = []

for ch_idx, sec in enumerate(soup.select('section.chapter'), start=1):
    head = sec.select_one('header.chapter-head h2, header.chapter-head')
    title = head.get_text(' ', strip=True) if head else f"Chapter {ch_idx}"
    title = re.sub(r'^CHAPTER\s+\d+\s*', '', title).strip()

    # Remove all old figures, images, emoticons, and sentence/paragraph number badges before reading text
    ch_sents = []
    ch_paras = []
    for el in sec.find_all(['p', 'h3', 'h4', 'li']):
        if el.find_parent('figure') or el.find_parent('header') or el.find_parent('details'):
            continue
        # Clone via BeautifulSoup string
        sub = BeautifulSoup(str(el), 'html.parser')
        # Remove badge/number/audio/emoji spans
        for rem in sub.select('.paragraph-label, .sentence-number, .p-num, .s-num, .para-label, .sent-num, .para-badge, .emo-icon, img, button, .badge'):
            rem.decompose()
        # Check if there are explicit sentence spans (.sent or [data-sent])
        sent_spans = sub.select('.sent, .sentence, [data-sent], [data-s]')
        if sent_spans:
            para_parts = []
            for sp in sent_spans:
                # Strip leading standalone numbers if any
                txt = re.sub(r'\s+', ' ', sp.get_text(' ', strip=True)).strip()
                txt = re.sub(r'^\d+\s+', '', txt).strip()
                if txt:
                    para_parts.append(txt)
                    ch_sents.append(txt)
            if para_parts:
                ch_paras.append(' '.join(para_parts))
        else:
            txt = re.sub(r'\s+', ' ', sub.get_text(' ', strip=True)).strip()
            txt = re.sub(r'^[A-Z]\s+\d+\s+', '', txt).strip()
            if txt and len(txt) > 1:
                ch_paras.append(txt)
                # Split into sentences cleanly
                parts = re.split(r'(?<=[.!?])\s+(?=[A-Z"\'\*0-9])', txt)
                for pt in parts:
                    pt = re.sub(r'^\d+\s+', '', pt).strip()
                    if pt:
                        ch_sents.append(pt)

    chapters_out.append({
        'chapter_index': ch_idx,
        'chapter_id': sec.get('id'),
        'title': title,
        'paragraphs': ch_paras,
        'sentences': ch_sents,
        'sentence_count': len(ch_sents),
    })
    for s in ch_sents:
        all_sentences.append({'chapter_index': ch_idx, 'chapter': title, 'text': s})

with open(os.path.join(DATA_DIR, 'book_text.json'), 'w', encoding='utf-8') as f:
    json.dump({
        'title': 'Magic Tree House Fact Tracker: Mummies and Pyramids',
        'source_url': 'https://kingspledu.github.io/mummies-pyramids-fact-reader/',
        'total_chapters': len(chapters_out),
        'total_sentences': len(all_sentences),
        'chapters': chapters_out,
    }, f, ensure_ascii=False, indent=2)

print(f"\nExtracted {len(chapters_out)} chapters, {len(all_sentences)} total sentences:")
for c in chapters_out:
    print(f"  [{c['chapter_index']:02d}] {c['title']}: {c['sentence_count']} sentences (sample: {c['sentences'][0][:60] if c['sentences'] else ''})")

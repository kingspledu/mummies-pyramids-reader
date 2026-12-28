import os
import re
import json
from html.parser import HTMLParser
from bs4 import BeautifulSoup

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\mummies-pyramids-reader'
DATA_DIR = os.path.join(PROJ, 'data')
RAW_HTML = os.path.join(DATA_DIR, 'source_raw.html')

with open(RAW_HTML, 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

# Inspect top-level page/section elements
sections = soup.select('section[id], article[id], [data-page], .page, .chapter')
print("Found elements:", len(sections))
for el in sections[:15]:
    print(" ", el.name, "id=", el.get('id'), "class=", el.get('class'), "data-page=", el.get('data-page'), "text_sample=", el.get_text(' ', strip=True)[:70])

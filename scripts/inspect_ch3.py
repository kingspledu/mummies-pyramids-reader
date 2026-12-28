import os
import re
import json
from bs4 import BeautifulSoup

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\mummies-pyramids-reader'
DATA_DIR = os.path.join(PROJ, 'data')
RAW_HTML = os.path.join(DATA_DIR, 'source_raw.html')

with open(RAW_HTML, 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

# Check child elements inside chapter-003
ch3 = soup.select_one('#chapter-003')
print("Child tags in chapter-003:")
for el in list(ch3.children)[:25]:
    if getattr(el, 'name', None):
        print(" ", el.name, el.get('class'), "->", el.get_text(' ', strip=True)[:90])

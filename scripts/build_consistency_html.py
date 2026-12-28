import shutil

SRC = r'C:\Users\고보민\.gemini\antigravity\scratch\pirates-reader\consistency.html'
DST = r'C:\Users\고보민\.gemini\antigravity\scratch\mummies-pyramids-reader\consistency.html'

s = open(SRC, encoding='utf-8').read()
repls = [
    ('Pirates — Character', 'Mummies and Pyramids — Character'),
    ('🏴‍☠️ Pirates', '🏺 Mummies &amp; Pyramids'),
    ('<em>Pirates</em>', '<em>Mummies and Pyramids</em>'),
    ('원서 113쪽(좌우 15쌍·회전 13쪽 보정 완료)', '기존 검증 115쪽 원문 텍스트 추출 기반'),
    ('대항해·해적 황금기 역사 고증 검증 완료', '고대 이집트(고·중·신왕국 &amp; 1922 발굴) 역사 고증 검증 완료'),
    ('2종 (188cm → 122cm)', '2종 (175cm → 122cm)'),
    ('바이킹 뿔 없는 투구 · 실제 17~18세기 선원복 · 시대별 범선 검증', '백색 아마포 의복 · 실제 방부 의식 · 피라미드 경사로 공법 · 1922 카터 발굴 검증'),
    ('lineup_1_golden_age_captains', 'lineup_1_pharaohs_explorers'),
    ('lineup_2_world_pirates_guides', 'lineup_2_royals_society_guides'),
    ('Golden Age Captains, Explorers &amp; Officers (188cm → 174cm', 'Pharaohs, Priests &amp; Explorers (175cm → 168cm'),
    ('Buccaneers, World Pirates, Heroines &amp; Guides (173cm → 122cm', 'Royals, Artisans, Villagers &amp; Guides (168cm → 122cm'),
    ('pr_theme', 'mp_theme'),
    ('#1b5e7a', '#9e6b21'),
    ('#4aa3c8', '#d9a441'),
    ('27, 94, 122', '158, 107, 33'),
    ('74, 163, 200', '217, 164, 65'),
    ("['ALL', 'Golden Age / Caribbean', 'Ancient / Viking / World', '19th Century / Modern']", "['ALL', 'Old Kingdom / Pyramids', 'New Kingdom / Tombs', '1922 / Modern Egypt']"),
    ("if (cat === 'Ancient / Viking / World') return e.includes('ancient') || e.includes('viking') || e.includes('barbary') || e.includes('far east') || e.includes('1492') || e.includes('elizabethan');", "if (cat === 'Old Kingdom / Pyramids') return e.includes('old kingdom') || e.includes('ancient egypt');"),
    ("if (cat === '19th Century / Modern') return e.includes('19th') || e.includes('1984') || e.includes('modern') || e.includes('1883');", "if (cat === '1922 / Modern Egypt') return e.includes('1922') || e.includes('modern') || e.includes('present') || e.includes('1822');"),
    ("return e.includes('golden') || e.includes('caribbean') || e.includes('1660') || e.includes('1701') || e.includes('royal navy');", "return e.includes('new kingdom');"),
]
for a, b in repls:
    s = s.replace(a, b)

# Replace the 6 rules cards cleanly with Ancient Egypt rules
old_rules_start = s.index('<div class="rules-grid">')
old_rules_end = s.index('</div>\n  </section>', old_rules_start) + len('</div>')
new_rules = '''<div class="rules-grid">
      <div class="rule-card"><h3>1. 고대 이집트 백색 아마포 의복 고증</h3><p>고대 이집트 남성의 주름진 백색 린넨 쉔디트(shendyt)와 여성의 칼라시리스(kalasiris), 왕족의 네메스(nemes) 두건·이중 왕관·우세크(usekh) 목걸이·파피루스 샌들을 철저히 고증했습니다.</p></div>
      <div class="rule-card"><h3>2. 경건한 실제 미라 제작·방부 의식</h3><p>할리우드식 괴물 미라 클리셰를 배제하고, 나트론 소금·4개의 카노푸스 단지·아마포 붕대·아누비스 자칼 가면 대방부사제가 집전하는 실제 고대 종교 의식을 재현했습니다.</p></div>
      <div class="rule-card"><h3>3. 노예가 아닌 조직적 피라미드 건설 공법</h3><p>나일강 범람기에 조직된 이집트 농민·석공들이 흙벽돌 경사로와 물 적신 모래 위 나무 썰매·구리 정·삼밧줄로 석회암 블록을 운반하던 고증 공법을 적용했습니다.</p></div>
      <div class="rule-card"><h3>4. 고·중·신왕국 vs 1922 발굴 시대 구분</h3><p>고왕국(조세르·쿠푸 피라미드)과 신왕국(왕가의 계곡 암굴 무덤·투탕카멘·람세스 2세), 1922년 하워드 카터 발굴(카키 탐험복·피스 헬멧·가스등)의 복식·도구를 엄격히 분리했습니다.</p></div>
      <div class="rule-card"><h3>5. Jack &amp; Annie 사막 탐험 신규 복장</h3><p>얼굴·연령·신장(130cm/122cm)은 시리즈 전체와 동일하게 유지하되, 이집트 사막·고고학 탐험에 어울리는 샌드 사파리 캐주얼 복장으로 신규 시트를 제작했습니다.</p></div>
      <div class="rule-card"><h3>6. v4 고속 3×2(1:1) · 시네마틱 화각</h3><p>Phase 3에서 596개 본문 문장 전체를 1문장=1장(640×640 1:1) · 3×2 워터마크 격리 및 연속 동일 화각 0% 규칙으로 전면 재제작합니다.</p></div>
    </div>'''
s = s[:old_rules_start] + new_rules + s[old_rules_end:]

open(DST, 'w', encoding='utf-8').write(s)
print('Wrote Mummies & Pyramids consistency.html cleanly!')

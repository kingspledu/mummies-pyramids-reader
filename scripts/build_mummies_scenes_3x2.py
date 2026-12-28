import os
import re
import json
import math
import shutil

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\mummies-pyramids-reader'
DATA_DIR = os.path.join(PROJ, 'data')
ASIDE_PWD = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-28_M3WDq34jEanMtEOk'

with open(os.path.join(DATA_DIR, 'book_text.json'), 'r', encoding='utf-8') as f:
    book = json.load(f)

CAMERA_POOL = [
    ("low_angle_heroic", "dramatic low-angle heroic shot looking upward"),
    ("wide_panoramic", "sweeping wide panoramic establishing shot"),
    ("extreme_closeup_macro", "intimate extreme close-up macro detail shot with shallow depth of field"),
    ("over_the_shoulder", "cinematic over-the-shoulder (OTS) perspective shot"),
    ("high_angle_overhead", "elevated high-angle bird's-eye shot looking down"),
    ("dynamic_diagonal_action", "dynamic diagonal action-tracking shot with kinetic energy"),
    ("backlit_silhouette", "atmospheric backlit rim-lit silhouette shot"),
    ("medium_three_quarter", "cinematic medium three-quarter character-in-environment shot"),
]
CAMERA_DESC = dict(CAMERA_POOL)

CHAR_SHORT = {
    'jack': 'Jack (8yo boy, round tortoiseshell glasses, sand-beige safari shirt, olive shorts, tan backpack)',
    'annie': 'Annie (7yo girl, wavy blonde pigtails, pale-yellow tee, khaki explorer vest, canvas sun-hat on back)',
    'pharaoh_ramses_ii': 'Pharaoh Ramses II (commanding New Kingdom pharaoh, blue-gold striped nemes, beaded collar, pleated white linen kilt)',
    'pharaoh_khufu': 'Pharaoh Khufu (Old Kingdom pharaoh, white-gold nemes, broad gold collar, crisp white linen shendyt kilt)',
    'pharaoh_zoser': 'Pharaoh Zoser (Old Kingdom pharaoh, white nemes over dark wig, ceremonial white linen robe)',
    'king_menes': 'King Menes (early Egyptian unifier king wearing the Red-and-White Double Crown pschent and white linen kilt)',
    'queen_hatshepsut': 'Queen Hatshepsut (regal female pharaoh, gold-lapis striped nemes, pleated white linen royal robe)',
    'king_tutankhamun': 'King Tutankhamun (17yo boy-king pharaoh, blue-gold nemes with golden cobra, ornate pectoral, white linen kilt)',
    'queen_ankhesenamun': 'Queen Ankhesenamun (young Egyptian queen, braided black wig with golden lotus circlet, flowing white linen gown)',
    'cleopatra': 'Queen Cleopatra VII (Ptolemaic queen, braided coiffure with gold diadem, draped ivory-gold linen gown)',
    'imhotep': 'Imhotep (wise shaved-head master architect, crisp high-waisted white linen vizier kilt, holding papyrus blueprint)',
    'anubis_embalmer_priest': 'High Embalmer Priest (wearing ceremonial black-and-gold jackal mask of Anubis, crisp white linen priest kilt)',
    'egyptian_scribe': 'Royal Egyptian Scribe (cropped dark hair, crisp white linen kilt, carrying wooden ink palette and reed brushes)',
    'pyramid_builder': 'Egyptian Pyramid Builder (sun-bronzed skilled worker, coarse linen sun-cloth headwrap and kilt, wooden mallet and rope)',
    'egyptian_farmer': 'Nile Valley Farmer (sun-tanned Egyptian farmer, plain undyed linen kilt, curved wooden Egyptian hoe)',
    'egyptian_woman_housewife': 'Ancient Egyptian Woman (braided dark hair, kohl-lined eyes, ankle-length white linen kalasiris dress, turquoise bead necklace)',
    'egyptian_child': 'Ancient Egyptian Child (8yo with traditional braided sidelock of youth, lightweight off-white linen tunic)',
    'tomb_artist_goldsmith': 'Royal Tomb Artisan (ochre-smudged forearms, white linen work kilt, holding reed paintbrushes and stone pigment bowl)',
    'ancient_tomb_robber': 'Ancient Tomb Intruder (wrapped dark-earth linen headcloth, dusty linen tunic, coiled hemp rope and oil lamp)',
    'temple_priest': 'Egyptian Temple Priest (clean-shaven head, spotless white linen priestly robe, holding bronze incense burner)',
    'howard_carter': 'Howard Carter (1922 British archaeologist, neat mustache, sand-khaki field suit, tie, tan pith helmet)',
    'lord_carnarvon': 'Lord Carnarvon (1922 British gentleman patron, cream linen tropical suit, panama sun hat, wooden cane)',
    'champollion': 'Jean-François Champollion (1822 French scholar, dark charcoal tailcoat, silk cravat, leather hieroglyphic notebook)',
    'modern_egyptologist': 'Modern Egyptian Archaeologist (olive cotton field shirt, khaki trousers, museum lanyard, archaeological brush)',
}

BG_SHORT = {
    'bg_nile_river_valley': 'broad shimmering Nile River bordered by lush green papyrus fields and golden Sahara cliffs',
    'bg_mudbrick_village': 'ancient Egyptian sun-dried mudbrick village with flat roofs and clay bread ovens',
    'bg_noble_villa_garden': 'ancient Egyptian noble courtyard villa with whitewashed columns and blue lotus reflection pool',
    'bg_scribe_school_papyrus': 'sunlit sandstone temple courtyard scribe school with rolled papyrus scrolls and ink palettes',
    'bg_egyptian_temple_karnak': 'monumental sandstone Egyptian temple with colossal painted lotus columns and golden sunbeams',
    'bg_embalming_tent_wabet': 'clean linen-draped ancient Egyptian embalming pavilion with limestone table, 4 alabaster canopic jars, and natron salt',
    'bg_funeral_barge_nile': 'gilded cedar funerary barge with lotus prow crossing calm amber sunset waters of the Nile',
    'bg_step_pyramid_saqqara': 'historic six-tiered limestone Step Pyramid of King Zoser rising over desert sands at Saqqara',
    'bg_giza_construction_ramps': 'Old Kingdom Great Pyramid construction site with wide mudbrick hauling ramps and limestone blocks on wooden sledges',
    'bg_giza_plateau_sphinx': 'three gleaming white limestone Great Pyramids of Giza and the Great Sphinx under clear azure sky',
    'bg_inside_great_pyramid': 'towering corbeled limestone Grand Gallery and red-granite King\'s Chamber inside the Great Pyramid lit by warm oil lamps',
    'bg_nile_stone_quarry': 'sun-drenched limestone quarry cliffs beside the Nile with heavy wooden stone barges moored at the quay',
    'bg_valley_of_the_kings': 'sun-scorched golden limestone canyon of the Valley of the Kings beneath the peak of el-Qurn',
    'bg_painted_burial_chamber': 'underground New Kingdom royal burial chamber with vividly painted ochre-and-lapis wall murals and stone sarcophagus',
    'bg_tomb_robbers_tunnel': 'narrow torchlit subterranean limestone tunnel cut into a sealed ancient Egyptian tomb wall',
    'bg_carter_excavation_1922': '1922 Valley of the Kings archaeological dig with canvas shade tents, wooden crates, and sixteen uncovered stone steps',
    'bg_tut_sealed_antechamber_1922': '1922 candlelit breach into King Tut\'s sealed antechamber packed with gleaming golden couches, chariots, and shrines',
    'bg_tut_treasures_gallery': 'museum-lit gallery displaying King Tut\'s solid-gold funerary mask inlaid with lapis lazuli and golden throne',
    'bg_rosetta_stone_hieroglyphs': 'dark granodiorite Rosetta Stone stele carved with ancient scripts beside crisp sandstone temple hieroglyphs',
    'bg_modern_giza_cairo': 'iconic weathered golden Pyramids of Giza at sunset alongside a bright modern Cairo museum gallery',
}

SANITIZE_RULES = [
    (r'\bdead\b', 'ancient departed'),
    (r'\bcorpse\b', 'preserved royal form'),
    (r'\bbody\b', 'preserved figure'),
    (r'\bbodies\b', 'preserved figures'),
    (r'\bcut open\b', 'carefully prepared'),
    (r'\bslice\b', 'ceremonial preparation'),
    (r'\bbrain\b', 'ceremonial vessel'),
    (r'\binternal organs?\b', 'sacred canopic offerings'),
    (r'\borgans?\b', 'sacred vessels'),
    (r'\bstomach|lungs|liver|intestines\b', 'sacred jars'),
    (r'\bhook\b', 'bronze ceremonial instrument'),
    (r'\bdeath\b', 'journey to the afterlife'),
    (r'\bdie(d|s)?\b', 'passed into the afterlife'),
    (r'\bkill(ed|ing|s)?\b', 'defeated'),
    (r'\bblood(y)?\b', 'dramatic'),
    (r'\bcurse(d)?\b', 'ancient legend'),
    (r'\brobber(s)?\b', 'tomb intruder'),
    (r'\brob(bed|bing)?\b', 'raided'),
    (r'\bsteal(ing)?\b', 'taking'),
    (r'\bstolen\b', 'missing'),
    (r'\bnaked\b', 'simple linen-clad'),
    (r'\bslave(s|ry)?\b', 'seasonal worker'),
]


def detect_chars(text, ch_idx):
    t = text.lower()
    found = []
    rules = [
        ('jack', ['jack', 'our ', 'we ', 'us ']),
        ('annie', ['annie']),
        ('howard_carter', ['carter', 'howard']),
        ('lord_carnarvon', ['carnarvon']),
        ('king_tutankhamun', ['tutankhamun', 'tut', 'boy king']),
        ('queen_ankhesenamun', ['ankhesenamun', 'his wife', 'young queen']),
        ('pharaoh_ramses_ii', ['ramses']),
        ('pharaoh_khufu', ['khufu', 'cheops', 'great pyramid']),
        ('pharaoh_zoser', ['zoser', 'djoser', 'step pyramid']),
        ('imhotep', ['imhotep', 'architect']),
        ('king_menes', ['menes', 'narmer', 'double crown', 'upper and lower']),
        ('queen_hatshepsut', ['hatshepsut']),
        ('cleopatra', ['cleopatra']),
        ('champollion', ['champollion', 'rosetta']),
        ('anubis_embalmer_priest', ['embalmer', 'mummif', 'natron', 'canopic', 'anubis', 'wrapping', 'linen strips', 'mummy']),
        ('temple_priest', ['priest', 'temple', 'god', 'goddess', 'ra ', 'osiris', 'isis', 'afterlife', 'ba ', 'ka ', 'amulet', 'funeral', 'opening of the mouth']),
        ('egyptian_scribe', ['scribe', 'hieroglyph', 'papyrus', 'writing', 'write', 'read']),
        ('pyramid_builder', ['builder', 'quarry', 'limestone', 'block', 'ramp', 'sledge', 'worker', 'build']),
        ('egyptian_farmer', ['farmer', 'farm', 'crop', 'wheat', 'barley', 'nile', 'flood', 'plow', 'harvest']),
        ('egyptian_child', ['child', 'children', 'kids', 'boy', 'girl', 'toy', 'game', 'senet', 'school']),
        ('egyptian_woman_housewife', ['woman', 'women', 'mother', 'wife', 'makeup', 'kohl', 'wig', 'jewelry', 'dress', 'linen']),
        ('tomb_artist_goldsmith', ['artist', 'paint', 'mural', 'goldsmith', 'craft', 'statue', 'mask', 'throne', 'chariot', 'shrine']),
        ('ancient_tomb_robber', ['robber', 'thief', 'thieves', 'tunnel', 'break into', 'steal', 'treasure']),
        ('modern_egyptologist', ['scientist', 'archaeologist', 'x-ray', 'museum', 'tourist', 'today', 'modern']),
    ]
    for cid, kws in rules:
        if any(kw in t for kw in kws) and cid not in found:
            found.append(cid)
    if not found:
        if ch_idx == 2:
            found = ['jack', 'annie']
        elif ch_idx == 10:
            found = ['howard_carter', 'king_tutankhamun']
        elif ch_idx == 6:
            found = ['anubis_embalmer_priest']
        elif ch_idx == 8:
            found = ['pyramid_builder']
        else:
            found = ['egyptian_scribe']
    return found[:2]


def detect_bg(text, ch_idx):
    t = text.lower()
    if any(k in t for k in ['rosetta', 'champollion', 'hieroglyph']):
        return 'bg_rosetta_stone_hieroglyphs'
    if any(k in t for k in ['step pyramid', 'saqqara', 'zoser', 'imhotep']):
        return 'bg_step_pyramid_saqqara'
    if any(k in t for k in ['sphinx', 'giza']) and not any(k in t for k in ['ramp', 'sledge', 'build']):
        return 'bg_giza_plateau_sphinx'
    if any(k in t for k in ['ramp', 'sledge', 'block', 'build the pyramid']):
        return 'bg_giza_construction_ramps'
    if any(k in t for k in ['quarry', 'barge', 'boat']) and ch_idx == 8:
        return 'bg_nile_stone_quarry'
    if any(k in t for k in ['grand gallery', 'king\'s chamber', 'passage', 'inside the pyramid']):
        return 'bg_inside_great_pyramid'
    if any(k in t for k in ['carter', 'carnarvon', '1922', 'steps', 'dig']) and ch_idx == 10:
        if any(k in t for k in ['wonderful things', 'candle', 'doorway', 'antechamber', 'couch', 'chariot']):
            return 'bg_tut_sealed_antechamber_1922'
        return 'bg_carter_excavation_1922'
    if any(k in t for k in ['mask', 'throne', 'treasures']) and ch_idx in (10, 11):
        return 'bg_tut_treasures_gallery'
    if any(k in t for k in ['valley of the kings', 'cliff', 'hidden tomb']):
        return 'bg_valley_of_the_kings'
    if any(k in t for k in ['robber', 'thief', 'thieves', 'tunnel', 'break into']):
        return 'bg_tomb_robbers_tunnel'
    if any(k in t for k in ['funeral', 'barge', 'procession', 'mourn']):
        return 'bg_funeral_barge_nile'
    if any(k in t for k in ['embalm', 'natron', 'canopic', 'wrap', 'mummif', 'resin']) or ch_idx == 6:
        return 'bg_embalming_tent_wabet'
    if any(k in t for k in ['temple', 'god', 'goddess', 'ra ', 'osiris', 'anubis', 'isis', 'priest']) or ch_idx == 5:
        return 'bg_egyptian_temple_karnak'
    if any(k in t for k in ['papyrus', 'scribe', 'school']):
        return 'bg_scribe_school_papyrus'
    if any(k in t for k in ['wealthy', 'noble', 'garden', 'pool', 'party', 'music', 'feast']):
        return 'bg_noble_villa_garden'
    if any(k in t for k in ['mudbrick', 'house', 'home', 'bread', 'oven', 'village', 'clothes', 'food']) or ch_idx == 4:
        return 'bg_mudbrick_village'
    if any(k in t for k in ['museum', 'tourist', 'today', 'x-ray', 'scientist']) or ch_idx == 12:
        return 'bg_modern_giza_cairo'
    if ch_idx == 9:
        return 'bg_painted_burial_chamber'
    if ch_idx == 7:
        return 'bg_funeral_barge_nile'
    if ch_idx == 8:
        return 'bg_giza_construction_ramps'
    return 'bg_nile_river_valley'


def pick_angle(text, prev_angle, used_in_sheet):
    t = text.lower()
    prefs = []
    if any(k in t for k in ['mask', 'amulet', 'scarab', 'hieroglyph', 'papyrus', 'ink', 'canopic', 'natron', 'kohl', 'jewelry', 'gold', 'candle', 'rosetta', 'bread', 'senet', 'toy']):
        prefs.append('extreme_closeup_macro')
    if any(k in t for k in ['pull', 'haul', 'drag', 'climb', 'dig', 'break', 'flood', 'sail', 'chariot', 'march', 'work', 'build']):
        prefs.append('dynamic_diagonal_action')
    if any(k in t for k in ['pyramid', 'sphinx', 'temple', 'pharaoh', 'column', 'tower', 'giant', 'tall', 'huge', 'statue']):
        prefs.append('low_angle_heroic')
    if any(k in t for k in ['tomb', 'dark', 'secret', 'tunnel', 'chamber', 'night', 'candle', 'afterlife', 'mystery', 'shadow']):
        prefs.append('backlit_silhouette')
    if any(k in t for k in ['nile', 'desert', 'egypt', 'valley', 'village', 'thousands', 'millions', 'land', 'river']):
        prefs.append('wide_panoramic')
    if any(k in t for k in ['map', 'layout', 'ramp', 'quarry', 'barge', 'procession', 'steps', 'garden', 'pool']):
        prefs.append('high_angle_overhead')
    if any(k in t for k in ['priest', 'scribe', 'carter', 'carnarvon', 'teacher', 'watch', 'look', 'peer', 'open']):
        prefs.append('over_the_shoulder')

    for code, _ in CAMERA_POOL:
        if code not in prefs:
            prefs.append(code)
    for code in prefs:
        if code != prev_angle and code not in used_in_sheet:
            return code
    for code in prefs:
        if code != prev_angle:
            return code
    return CAMERA_POOL[0][0]


scenes = []
prev_angle = None
sheet_used = set()

# Core narrative chapters 2..12 (Dear Readers through Ch. 9 Gifts of the Pyramids and Mummies)
for ch in book['chapters']:
    ci = ch['chapter_index']
    if not (2 <= ci <= 12):
        continue
    for sent in ch['sentences']:
        idx = len(scenes)
        if idx % 6 == 0:
            sheet_used = set()
        ang = pick_angle(sent, prev_angle, sheet_used)
        assert ang != prev_angle
        prev_angle = ang
        sheet_used.add(ang)
        sid = f"s{idx+1:03d}"
        scenes.append({
            'scene_id': sid,
            'index': idx + 1,
            'chapter_index': ci,
            'chapter': ch['title'],
            'text': sent,
            'characters': detect_chars(sent, ci),
            'background': detect_bg(sent, ci),
            'camera_angle': ang,
            'camera_desc': CAMERA_DESC[ang],
            'image': f"assets/scenes/{sid}.jpg",
        })

for i in range(1, len(scenes)):
    assert scenes[i]['camera_angle'] != scenes[i - 1]['camera_angle']

with open(os.path.join(DATA_DIR, 'scenes.json'), 'w', encoding='utf-8') as f:
    json.dump({'total_scenes': len(scenes), 'scenes': scenes}, f, ensure_ascii=False, indent=2)

panel_labels = [
    "Panel 1 (Top-Left square)",
    "Panel 2 (Top-Center square)",
    "Panel 3 (Top-Right square)",
    "Panel 4 (Bottom-Left square)",
    "Panel 5 (Bottom-Center square)",
    "Panel 6 (Bottom-Right square)",
]

sheets = []
num_sheets = math.ceil(len(scenes) / 6)
for si in range(num_sheets):
    chunk = scenes[si * 6 : (si + 1) * 6]
    p_descs, sids = [], []
    for pi in range(6):
        if pi < len(chunk):
            sc = chunk[pi]
            sids.append(sc['scene_id'])
            c_txt = " & ".join(CHAR_SHORT[c] for c in sc['characters'])
            bg_txt = BG_SHORT[sc['background']]
            p_descs.append(f"{panel_labels[pi]} [{sc['camera_desc']}]: Depict \"{sc['text']}\" featuring {c_txt} in {bg_txt}.")
        else:
            p_descs.append(f"{panel_labels[pi]} [sweeping wide panoramic shot]: Golden sunset over the Great Pyramids of Giza and the shimmering Nile River.")
    prompt = (
        "16:9 horizontal layout strictly divided into TWO regions: "
        "LEFT 84% of the canvas is a clean 3-column by 2-row (3x2) grid of SIX EQUAL 1:1 SQUARE photorealistic 35mm Kodak film stills "
        "separated by crisp thin pure-white (#FFFFFF) grid lines; "
        "RIGHT 16% of the canvas is COMPLETELY BLANK SOLID PURE WHITE (#FFFFFF) empty vertical margin with nothing in it. "
        "Zero text, zero labels, zero captions, zero borders, zero watermarks inside the 6 squares. "
        "Strict ancient Egyptian historical accuracy: authentic white linen garments, reverent historical embalming and pyramid ramps, no Hollywood zombie mummies or modern anachronisms. "
        + " ".join(p_descs)
    )
    for pat, rep in SANITIZE_RULES:
        prompt = re.sub(pat, rep, prompt, flags=re.IGNORECASE)

    sheets.append({
        'sheet_id': f"sheet3x2_{si+1:03d}",
        'sheet_index': si + 1,
        'scene_ids': sids,
        'angles': [sc['camera_angle'] for sc in chunk],
        'prompt': prompt,
    })

out_sheets = os.path.join(DATA_DIR, 'scene_sheets_3x2.json')
with open(out_sheets, 'w', encoding='utf-8') as f:
    json.dump({'total_sheets': len(sheets), 'total_scenes': len(scenes), 'sheets': sheets}, f, ensure_ascii=False, indent=2)

if os.path.exists(ASIDE_PWD):
    shutil.copy2(out_sheets, os.path.join(ASIDE_PWD, 'mummies_sheets_3x2.json'))

print(f"Built {len(scenes)} Mummies & Pyramids scenes (0 consecutive duplicate angles!) -> {len(sheets)} 3x2 sheets staged!")

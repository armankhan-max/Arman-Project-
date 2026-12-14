"""rank the licensed + downloaded Mixkit clips into topic pools -> build/pools.json
usage: python3 pools.py            (needs CLIP model; run after new clips are downloaded)"""
import os, sys, json, re
import numpy as np
S = os.environ['VIDEO_WORK']
sys.path.insert(0, f'{S}/clip')

NEG = re.compile(r'zombie|creepy|horror|halloween|vampire|blood|ghost|witch|scary|gun|weapon|rifle|bikini|lingerie|kiss|'
                 r'dancer|dancing|yoga|selfie|wine|beer|cocktail|champagne|christmas|santa|3d|animation|cartoon|logo|'
                 r'chroma|green screen|vertical|portrait of a|model pos|fashion|bonds|molecul|atom\b', re.I)

CATS = {
    'street':   (r'street food|vendor|stall|market|chinatown|lamps|night market', 'a busy street food market at night with food stalls'),
    'grill':    (r'grill|skewer|kebab|roast|barbecue|bbq|charcoal|spit|coals', 'meat grilling on skewers over hot charcoal'),
    'chicken':  (r'chicken', 'raw chicken meat on a cutting board'),
    'meat':     (r'meat|steak|beef|lamb|pork|butcher|sausage|ribs', 'chef cutting raw red meat with a knife'),
    'frying':   (r'fry|frying|fried|wok|hot oil|deep', 'food frying in hot oil in a pan'),
    'oil':      (r'cooking oil|olive oil|sesame oil|frying pan|hot oil|oil in a pan|oil to a', 'pouring cooking oil from a bottle'),
    'cooking':  (r'cook|chef|kitchen|stove|pan\b', 'a cook preparing food in a kitchen'),
    'egg':      (r'\begg|whisk|mayonnaise', 'cracking eggs into a bowl and whisking'),
    'eating':   (r'\beat\b|\beats\b|eating|\bbite|burger|sandwich|snack', 'a person eating fast food'),
    'hospital': (r'hospital|patient|\biv\b|nurse|vital signs', 'a patient lying in a hospital bed'),
    'doctor':   (r'doctor|x-ray|scan|mri|surgeon|physician', 'a doctor looking at an x-ray scan'),
    'ambulance':(r'ambulance|emergency|paramedic|siren', 'an ambulance driving with flashing lights'),
    'sick':     (r'stomach|sick|\bpain\b|\bache|fever|cough|thermometer|\bill\b|nause', 'a person holding their stomach in pain'),
    'lab':      (r'lab|scientist|microscope|sample|petri|pipette|test tube|research', 'a scientist in a laboratory with test tubes'),
    'germs':    (r'bacteri|virus|\bcells?\b|microb|germ', 'bacteria and germs under a microscope'),
    'police':   (r'police|arrest|handcuff|crime scene|detective|cop\b|officer', 'police officers arresting a suspect'),
    'court':    (r'courtroom|courthouse|judge\b|gavel|sentence|prison|jail|lawyer|verdict|justice', 'a judge with a gavel in a courtroom'),
    'money':    (r'money|cash|banknote|coins|counting|bills', 'stacks of cash money being counted'),
    'news':     (r'newspaper|reporter|presenter|newscaster|news broadcast|press conference|interview', 'a television news broadcast'),
    'drain':    (r'drain|sewer|gutter|dirty water|garbage|trash|rubbish|waste|landfill|dump', 'dirty water flowing into a drain'),
    'smoke':    (r'smoke|vapor|vapour|fog|steam|dry ice|mist', 'white smoke rising on a dark background'),
    'frozen':   (r'frozen|freez|\bice\b|ice cube|cold|nitrogen|cryo', 'ice and freezing cold vapor'),
    'kids':     (r'\bkid|child|boy\b|girl\b|children|little', 'children eating snacks and having fun'),
    'fair':     (r'fair\b|carnival|amusement|festival|carousel|ferris|ride', 'a colorful carnival fair at night'),
    'candy':    (r'candy|sweets|lollipop|sugar|cotton candy|candy floss|donut|dessert', 'colorful candy and sweets'),
    'dye':      (r'\bink\b|\bdye|colou?red (liquid|powder|smoke)|powder|pigment', 'colorful dye swirling in liquid'),
    'water':    (r'water|glass|tap\b|drink|pour', 'water being poured into a glass'),
    'spice':    (r'spice|chili|chilli|pepper|powder|masala|seasoning', 'red chili and spices at a market'),
    'fish':     (r'fish|seafood|salmon|sushi|shrimp|octopus|squid|tuna', 'fresh raw fish at a seafood market'),
    'lime':     (r'\blime|lemon|citrus', 'squeezing lime juice'),
    'fishing':  (r'fisherm|fishing|boat|\bnet\b|river|pier|harbo', 'a fisherman on a river in Asia'),
    'dumpling': (r'dumpling|steam|bun\b', 'steamed dumplings'),
    'rice':     (r'\brice|mochi|dough|knead|pound|flour', 'sticky rice dough being kneaded'),
    'elderly':  (r'elderly|old man|old woman|grandm|grandp|senior|aged|grandparent', 'an elderly person eating a meal'),
    'japan':    (r'tokyo|japan|kyoto|osaka|japanese|shrine|temple', 'a street in Tokyo Japan'),
    'korea':    (r'seoul|korea|busan|korean', 'Seoul South Korea city at night'),
    'china':    (r'china|chinese|shanghai|beijing|hong kong|chinatown|shenzhen', 'a crowded city street in China'),
    'india':    (r'india|indian|delhi|mumbai|kolkata|varanasi|jaipur', 'a busy street in India'),
    'thai':     (r'thai|bangkok|rice field|paddy|village|rural|farm', 'rural rice fields and villages in Thailand'),
    'city':     (r'city|traffic|night|street|downtown|skyline', 'city traffic at night'),
    'cityg':    (r'city|traffic|night|street|downtown|skyline', 'city traffic at night'),
    'market':   (r'market|stall|vendor|bazaar', 'a busy outdoor food market with stalls'),
    'warehouse':(r'warehouse|cargo|freight|forklift|shipping container', 'trucks and a warehouse with cargo'),
    'factory':  (r'factory|industrial|machine|production|plant', 'an industrial factory'),
    'crowd':    (r'crowd|people walking|pedestrian|busy', 'a crowd of people walking in a city'),
    'choke':    (r'cough|chok|throat|breath|swallow', 'a person coughing and choking'),
    'school':   (r'school|classroom|student|teacher', 'children in a school classroom'),
}

_FD = {}
# category-specific exclusions (a regex hit alone must not pull these in; CLIP can't save them either)
CNEG = {
    'court': r'basketball|tennis|volleyball|sport|play|highway|food court|courtyard',
    'oil': r'paint|artwork|artist|canvas|ink|essential|massage|skin|hair|engine|car\b|drilling|refinery|crude|serum',
    'news': r'great news|good news|happy|surprised|ghetto|retro|static',
    'cityg': r'tokyo|japan|kyoto|times square|new york|manhattan|london|english|england|paris|chinatown|chinese|shrine|temple|cathedral|church|venice|rome|europe|snow|hollywood|las vegas|bridge|factory|industrial|garbage|dirty|damaged|fabric|trash|rubbish|plant\b|petrochemical|refinery',
    'thai': r'english|england|cathedral|church|europe|snow|alps|italy|france|tuscany|vineyard|truck|farmer',
    'market': r'stock market|trading|bagel|antique|second-hand',
    'dye': r'coral|fish|hair|makeup|nail|eye shadow',
    'candy': r'fabric|field|plant|cloth|birthday',
    'sick': r'painter|painting',
    'police': r'toy|costume|party',
    'fair': r'birthday|wedding',
    'eating': r'dog|cat\b|horse|bird|animal|cow',
    'korea': r'chinatown|chinese|factory|tokyo|japan',
    'elderly': r'fabric|dirty|garbage|damaged',
    'fishing': r'garbage|bottles|dirty|elephant|plastic|snow|canada|forest|winter|frozen',
    'fish': r'fried|breaded|aquarium|tropical|reef|coral|projection',
    'crowd': r'tokyo|japan|times square|new york',
}

def file_dur(v):
    """real length of the downloaded file (big clips were trimmed to 30 s to save disk)"""
    cf = f'{S}/build/file_dur.json'
    if not _FD and os.path.exists(cf): _FD.update(json.load(open(cf)))
    f = f'{S}/assets/mk/{v}.mp4'
    if not os.path.exists(f): return 9999.0
    key = f'{v}:{os.path.getsize(f)}'
    if key not in _FD:
        import subprocess
        r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip()
        _FD[key] = float(r) if r else 0.0
        json.dump(_FD, open(cf, 'w'))
    return _FD[key]

def main(want=False):
    idx = json.load(open(f'{S}/assets/mixkit/index.json'))
    lic = json.load(open(f'{S}/assets/mixkit/lic.json'))
    meta = json.load(open(f'{S}/assets/mk/meta.json'))
    if want:   # free clips that would enter a pool -> worth downloading
        ok = [v for v in lic if lic[v][0] == 'videoFree']
    else:
        ok = [v for v in meta if not meta[v].get('skip') and lic.get(v, ['?'])[0] == 'videoFree'
              and os.path.exists(f'{S}/assets/mk/{v}.mp4') and os.path.getsize(f'{S}/assets/mk/{v}.mp4') > 100000]
    desc = {v: (idx.get(v, {}).get('desc') or idx.get(v, {}).get('title') or '') for v in ok}
    ok = [v for v in ok if not NEG.search(desc[v])]
    z = np.load(f'{S}/assets/mixkit/emb.npz', allow_pickle=True)
    eid = {str(v): i for i, v in enumerate(z['ids'])}
    E = z['E']
    import clipscore as CS
    names = list(CATS)
    T = CS.text_emb([CATS[n][1] for n in names])
    out = {'_dur': {v: min(lic[v][1], file_dur(v)) for v in ok}, '_desc': desc}
    for j, n in enumerate(names):
        rx = re.compile(CATS[n][0], re.I)
        cneg = re.compile(CNEG[n], re.I) if n in CNEG else None
        rows = []
        for v in ok:
            if cneg and cneg.search(desc[v]): continue
            cs = float(E[eid[v]] @ T[j] * 100) if v in eid else 20.0
            hit = bool(rx.search(desc[v]))
            if hit or cs >= 28.5:
                rows.append((v, cs + (6 if hit else 0)))
        rows.sort(key=lambda r: -r[1])
        out[n] = [r[0] for r in rows]
    if want:
        ids = sorted({v for n in names for v in out[n]}, key=int)
        print(' '.join(ids)); return
    json.dump(out, open(f'{S}/build/pools.json', 'w'), indent=0)
    print(len(ok), 'usable clips;', {n: len(out[n]) for n in names})

if __name__ == '__main__':
    main(want=len(sys.argv) > 1 and sys.argv[1] == 'want')

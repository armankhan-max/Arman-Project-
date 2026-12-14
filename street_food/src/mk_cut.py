"""make product cutouts with rembg, pick the best candidate per item by CLIP + alpha coverage.
usage: python3 mk_cut.py            (reads CUTS below; writes assets/cut/cut_<name>.png + credits.json)"""
import os, sys, json, glob
import numpy as np
from PIL import Image
S = os.environ['VIDEO_WORK']
sys.path.insert(0, f'{S}/clip')
A = f'{S}/assets'

CUTS = {
    'shawarma': (['Chicken_Shawarma_Roll', 'Shawerma_Roll', 'Spicy_Chicken_Shawarma_Roll', 'Shawarma_roll_snack'], 'a chicken shawarma wrap sandwich'),
    'oil':      (['Sunflower_refined_oil'], 'a plastic bottle of yellow cooking oil'),
    '_oil_alt': (['c_Cooking_oil_jpg', 'oil_bottle', 'Oil_bottle', 'oil_bottles', 'Cooking_oil', 'cooking_oil', 'Sunflower_oil', 'Vegetable_oil'], 'a plastic bottle of yellow cooking oil'),
    'koipla':   (['c_Koi_pla_jpg'], 'a plate of raw fish salad with herbs'),
    'dragon':   (['c_Dragon_Breath_jpg', 'Dragon_Breath_in_Making'], 'a cup of colorful cereal balls with white smoke'),
    'pani':     (['Crispy_Pani_Puri', 'Panipuri_Golgappa_Phuchka', 'Golgappa_Indian_street_food', 'Puri_For_Pani_Puri'], 'a plate of pani puri, round crispy hollow puris'),
    'candy':    (['c_Cotton_candy_JPG', 'Bombay_Mitayi_03', 'Bombay_Mitayi_01', 'Cotton_Candy_Seller_02', 'candy_floss', 'Cotton_candy'], 'a pink cotton candy on a stick'),
    'skewer':   (['Lamb_kebab_skewer', 'tamarisk_skewers', 'red_willow_twig_lamb', 'lamb_skewers', 'Lamb_skewers', 'Chuanr', 'chuanr', 'Jumbo_kebab_at_Xinjiang', 'skewers'], 'grilled lamb meat skewers'),
    'sannakji': (['Korean_cuisine_Sannakji', 'San_nakji_32013691345', 'San_nakji_31896887571', 'Sliced_Raw_Octopus'], 'a plate of chopped raw octopus tentacles'),
    'mochi':    (['Daifuku_001', 'Daifuku_002', 'Two_pieces_of_daifuku', 'Handmade_mochi', 'Kashiwa_mochi'], 'round white mochi rice cakes'),
    'momo':     (['Steamed_Momos_KOLKATA', 'Nepali_Veg_Momo', 'Vegetable_Momos_Yak_Yeti', 'Chicken_Momo_with_Sauce', 'Momo_food'], 'a plate of steamed momo dumplings'),
    'ceviche':  (['Ceviche_del_Per', 'Best_Ceviche_Ever', 'Ceviche_Mixto', 'Ceviche_de_pescado_La_Punta'], 'a bowl of ceviche, raw fish with lime and onion'),
}

def candidates(subs):
    out = []
    for sub in subs:
        for f in sorted(glob.glob(f'{A}/commons/*')):
            b = os.path.basename(f)
            if sub in b and b.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')) and f not in out:
                out.append(f)
    return out[:4]

def main(only=None):
    from rembg import remove, new_session
    import clipscore as CS
    sess = new_session('isnet-general-use')
    os.makedirs(f'{A}/cut', exist_ok=True)
    cf = f'{A}/cut/credits.json'
    cred = json.load(open(cf)) if os.path.exists(cf) else {}
    for name, (subs, prompt) in CUTS.items():
        if only and name not in only: continue
        cands = candidates(subs)
        if not cands:
            print(name, 'NO SOURCE'); continue
        T = CS.text_emb([prompt])[0]
        best = None
        for src in cands:
            im = Image.open(src).convert('RGB')
            im.thumbnail((1400, 1400))
            out = remove(im, session=sess)
            a = np.array(out)[:, :, 3]
            cov = (a > 128).mean()
            ys, xs = np.where(a > 128)
            if len(xs) < 100: print(' ', os.path.basename(src), 'empty'); continue
            box = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
            crop = out.crop(box)
            bbfrac = (box[2] - box[0]) * (box[3] - box[1]) / (a.shape[0] * a.shape[1])
            fill = (np.array(crop)[:, :, 3] > 128).mean()
            # score cutout on neutral gray
            bg = Image.new('RGB', crop.size, (128, 128, 128)); bg.paste(crop, mask=crop.split()[3])
            arr = np.array(bg)[:, :, ::-1]
            sc = float(CS.img_emb([arr])[0] @ T * 100)
            ok = 0.04 < cov < 0.85 and fill > 0.35 and min(crop.size) >= 380
            print(f'  {os.path.basename(src)[:50]:50s} cov={cov:.2f} fill={fill:.2f} bb={bbfrac:.2f} clip={sc:.1f} {"ok" if ok else "BAD"}')
            key = sc + (0 if ok else -100)
            if best is None or key > best[0]: best = (key, crop, src)
        if best:
            crop = best[1]
            crop.thumbnail((1100, 1100))
            crop.save(f'{A}/cut/cut_{name}.png')
            cred[f'cut_{name}.png'] = best[2]
            print(name, '->', os.path.basename(best[2]), round(best[0], 1))
    json.dump(cred, open(cf, 'w'), indent=1)

if __name__ == '__main__':
    main(sys.argv[1:] or None)

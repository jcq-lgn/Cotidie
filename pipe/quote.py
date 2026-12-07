"""Format « citation » (8-10 s, sans voix) : visage du sujet + phrase choc en gros texte + hard tek intégrée.

Usage : python3 pipe/quote.py videos/NNN_slug.json out/NNN_slug.mp4
JSON : {"format": "citation", "name": "MUHAMMAD ALI", "quote": "Souffre maintenant. Vis en *champion*.",
        "imgs": ["p_ali_0", "p_ali_2"], "label": "BOXEUR · 1942-2016", "duration": 9, ...champs de description...}
- name : affiché en haut dès la 1re image (le spectateur reconnaît le visage ET le nom).
- quote : 6 à 16 mots ; *mot* = bleu glacé ; les mots tombent un par un sur les temps.
- imgs : 1 à 3 images (pour une personnalité moderne : uniquement ses photos).
"""
import json, os, re, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.io import wavfile

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import render2 as R
import hardtek
from phonk import SR

BPM = 185
BEAT = 60 / BPM
F_Q = ImageFont.truetype(R.ANTON, 118)
F_NAME = ImageFont.truetype(R.ANTON, 76)


def words_of(text):
    out = []
    for part in re.split(r"(\*[^*]+\*)", text):
        for w in part.strip("*").split():
            if out and re.fullmatch(r"[.,;:!?…»]+", w): out[-1] = (out[-1][0] + w, out[-1][1])  # ponctuation collée
            else: out.append((w, part.startswith("*")))
    return out


def layout(words, font, maxw=900):
    lines, cur = [], []
    for w in words:
        if cur and font.getlength(" ".join(x for x, _ in cur + [w])) > maxw:
            lines.append(cur); cur = []
        cur.append(w)
    if cur: lines.append(cur)
    return lines


def render(script, out_path):
    total = float(script.get("duration", 9.0))
    imgs = script["imgs"][:3]
    words = words_of(script["quote"])
    font = F_Q if len(words) <= 10 else ImageFont.truetype(R.ANTON, 100)
    lines = layout(words, font)
    t0 = 0.35                                    # premier mot presque immédiat
    wt = [t0 + i * BEAT for i in range(len(words))]
    full_t = wt[-1] + BEAT
    swaps = [0.0] + [full_t + 0.6 + i * 1.6 for i in range(len(imgs) - 1)]  # changement d'image après la phrase
    bgs = R.make_bgs(); dust = R.Dust(); streak = R.Streaks()
    name = script.get("name", "").upper(); label = script.get("label", "").upper()
    lh = int(font.size * 1.08); y0 = 1150 - (len(lines) - 1) * lh // 2
    tmp = tempfile.mkdtemp()
    vid = os.path.join(tmp, "v.mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{R.W}x{R.H}",
                           "-r", str(R.FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "21",
                           "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
    rng = np.random.default_rng(2)
    grain = [np.clip(rng.normal(0, 4, (R.H // 2, R.W // 2)), -12, 12).astype(np.int16) for _ in range(4)]
    for f in range(int(total * R.FPS)):
        t = f / R.FPS
        blue = full_t <= t < full_t + 0.5      # punch bleu quand la phrase est complète
        base = bgs["blue" if blue else "dark"].astype(np.int16) + np.repeat(np.repeat(grain[(f // 2) % 4], 2, 0), 2, 1)[..., None]
        fr = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
        ov = Image.new("RGBA", (R.W, R.H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        (streak.draw(d, t) if blue else dust.draw(d, t, (190, 230, 255))); fr.alpha_composite(ov)
        # image : pulsation sur chaque temps, lente poussée, coupe franche aux changements
        k = max(i for i, s in enumerate(swaps) if s <= t)
        im = R.asset(imgs[k]); ti = t - swaps[k]
        ph = (t % BEAT); pulse = 1 + 0.03 * max(0.0, 1 - ph / 0.09)
        z = (1.0 + 0.05 * ti) * pulse * (1 + 0.25 * (1 - R.ease_out(ti / 0.15)) if k else 1)
        r = min(820 / im.width, 740 / im.height) * z
        sub = im.resize((max(2, int(im.width * r)), max(2, int(im.height * r))), Image.BILINEAR)
        fr.alpha_composite(sub, (int(R.W / 2 - sub.width / 2), int(730 - sub.height / 2)))
        # voile sombre sous le texte pour la lisibilité
        if t >= t0 - 0.1:
            g = Image.new("RGBA", (R.W, R.H), (0, 0, 0, 0))
            ImageDraw.Draw(g).rectangle([0, y0 - lh, R.W, y0 + len(lines) * lh], fill=(4, 8, 14, 150))
            fr.alpha_composite(g.filter(ImageFilter.GaussianBlur(40)))
        # nom en haut dès la 1re image
        if name:
            R.text_sh(fr, (R.W / 2, 215), name, F_NAME, R.ICE + (255,), anchor="mm", blur=6)
            if label: R.text_sh(fr, (R.W / 2, 290), label, R.F_SMALL, R.WHITE + (230,), anchor="mm", blur=4)
        # la phrase, mot par mot
        i = 0
        for li, line in enumerate(lines):
            txt = " ".join(x for x, _ in line); x = R.W / 2 - font.getlength(txt) / 2; y = y0 + li * lh
            for w, acc in line:
                if t >= wt[i]:
                    a = R.ease_out((t - wt[i]) / 0.12); s = 1 + 0.35 * (1 - a)
                    col = (R.ICE if acc else R.WHITE) + (int(255 * a),)
                    lay = Image.new("RGBA", (int(font.getlength(w) + 40), lh + 40), (0, 0, 0, 0))
                    ld = ImageDraw.Draw(lay)
                    ld.text((20, lh // 2 + 20), w, font=font, fill=(0, 0, 0, int(220 * a)), anchor="lm", stroke_width=6, stroke_fill=(0, 0, 0, int(200 * a)))
                    ld.text((20, lh // 2 + 20), w, font=font, fill=col, anchor="lm")
                    if s != 1: lay = lay.resize((int(lay.width * s), int(lay.height * s)), Image.BILINEAR)
                    cx = x + font.getlength(w) / 2
                    fr.alpha_composite(lay, (int(cx - lay.width / 2), int(y - lay.height / 2)))
                x += font.getlength(w + " "); i += 1
        R.text_sh(fr, (R.W / 2, 1560), R.HANDLE, R.F_SMALL, (170, 190, 205, 200), anchor="mm", blur=4)
        out = fr.convert("RGB")
        if blue and t - full_t < 0.12:
            out = Image.blend(out, Image.new("RGB", out.size, (230, 245, 255)), 0.6 * (1 - (t - full_t) / 0.12))
        if any(0 <= t - w < 0.05 for w in wt[:1] + [full_t]): out = R.chroma(out, 10)
        ff.stdin.write(out.tobytes())
    ff.stdin.close(); ff.wait()
    music = hardtek.beat(total, 0.0, seed=3, bpm=BPM)
    fade = int(0.6 * SR); music[-fade:] *= np.linspace(1, 0, fade)
    wav = os.path.join(tmp, "m.wav"); wavfile.write(wav, SR, (music * 0.9).astype(np.float32))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", vid, "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-shortest", "-movflags", "+faststart", out_path], check=True)
    json.dump(dict(title=script.get("title"), duration=total), open(out_path[:-4] + ".json", "w"), ensure_ascii=False)
    print("done", out_path, total)


if __name__ == "__main__":
    render(json.load(open(sys.argv[1])), sys.argv[2])

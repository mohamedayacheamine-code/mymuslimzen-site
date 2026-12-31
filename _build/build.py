# Génère index.html (fr), en/index.html et ar/index.html à partir d'un seul modèle.
# Usage : python _build/build.py   (depuis la racine du site)
import json, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
T = json.loads((ROOT / "_build" / "textes.json").read_text(encoding="utf-8"))
SITE = "https://mymuslimzen.fr"
PATHS = {"fr": "/", "en": "/en/", "ar": "/ar/"}
LABELS = {"fr": "FR", "en": "EN", "ar": "عربي"}
MAIL = "contact@mymuslimzen.fr"
SOCIAL = [
    ("YouTube", "https://www.youtube.com/@MyMuslimZen"),
    ("Instagram", "https://www.instagram.com/mymuslimzen/"),
    ("Facebook", "https://www.facebook.com/profile.php?id=61598084379334"),
    ("X", "https://x.com/mymuslimzen"),
    ("LinkedIn", "https://www.linkedin.com/company/mymuslimzen/"),
    ("TikTok", "https://www.tiktok.com/@mymuslim.zen"),
]
FOLLOW = {"fr": "Suivez-nous", "en": "Follow us", "ar": "تابعونا"}
VIDEO_DATE = {"fr": "2026-12-30T23:09:02+01:00", "en": "2026-12-30T23:48:54+01:00", "ar": "2026-12-30T23:48:54+01:00"}

LOGO = ('<svg width="20" height="20" viewBox="0 0 24 24" fill="none" aria-hidden="true">'
        '<path d="M15.5 3.5a8.5 8.5 0 1 0 5 15.2A7 7 0 1 1 15.5 3.5Z" fill="#e7c27a"/>'
        '<circle cx="17.5" cy="7.5" r="1.4" fill="#e7c27a"/></svg>')


def e(s):
    return html.escape(s, quote=True)


def page(lang):
    FILM = {
        "fr": ("Présentation vidéo · 1 minute", "MyMuslim Zen en une minute",
               "Les horaires, le Coran, la Qibla et le coach de récitation par IA, présentés en vidéo. Présentatrice et voix générées par IA.",
               "Vidéo de présentation de MyMuslim Zen"),
        "en": ("Video tour · under a minute", "MyMuslim Zen in under a minute",
               "Prayer times, the Quran, Qibla and the AI recitation coach, in a short video. AI-generated voice.",
               "MyMuslim Zen presentation video"),
        "ar": ("عرض بالفيديو · دقيقة واحدة", "MyMuslim Zen في دقيقة",
               "المواقيت والقرآن والقبلة ومدرّب التلاوة بالذكاء الاصطناعي في فيديو قصير. صوت مُولَّد بالذكاء الاصطناعي.",
               "فيديو تعريفي بتطبيق MyMuslim Zen"),
    }
    fe, fh, fs, fa = FILM[lang]
    film = f"""<section id="video" class="alt"><div class="wrap">
  <div class="eyebrow">{fe}</div>
  <h2>{fh}</h2>
  <p class="sub">{fs}</p>
  <div class="film"><video controls playsinline preload="none" poster="/assets/video/presentation-{lang}.webp" aria-label="{fa}">
    <source src="/assets/video/presentation-{lang}.mp4" type="video/mp4"></video></div>
</div></section>
"""
    t = T[lang]
    rtl = lang == "ar"
    mailto = f"mailto:{MAIL}?subject={t['tester_subject_url']}"
    alt = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{p}">' for l, p in PATHS.items())
    alt += f'\n<link rel="alternate" hreflang="x-default" href="{SITE}/">'
    switch = "".join(
        f'<a href="{PATHS[l]}" hreflang="{l}" lang="{l}"{" aria-current=\"page\"" if l == lang else ""}>{LABELS[l]}</a>'
        for l in PATHS)
    chips = "".join(f'<span class="chip">{c}</span>' for c in t["chips"])
    stats = "".join(f'<div class="stat"><b>{a}</b><span>{b}</span></div>' for a, b in t["stats"])
    ai_cards = "".join(
        f'<article class="aicard"><div class="ico">{i}</div><h3>{h}</h3><p>{p}</p>'
        + (f'<span class="badge">{b}</span>' if b else "") + "</article>"
        for i, h, p, b in t["ai_cards"])
    steps = "".join(
        f'<li><span class="n">{n}</span><div><b>{h}</b><span>{p}</span></div></li>'
        for n, (h, p) in enumerate(t["steps"], 1))
    tabs, panes = [], []
    for k, (num, label, title, desc) in enumerate(t["demo"]):
        sel = "true" if k == 0 else "false"
        tabs.append(f'<button role="tab" id="tab{k}" aria-controls="pane{k}" aria-selected="{sel}" data-i="{k}">{label}</button>')
        panes.append(
            f'<figure class="pane" role="tabpanel" id="pane{k}" aria-labelledby="tab{k}"{"" if k == 0 else " hidden"}>'
            f'<div class="phone sm"><img src="/assets/img/{lang}-{num}.webp" width="540" height="960" loading="lazy" alt="{e(title)}"></div>'
            f'<figcaption><h3>{title}</h3><p>{desc}</p></figcaption></figure>')
    feats = "".join(f'<div class="card"><div class="ico">{i}</div><b>{h}</b><p>{p}</p></div>' for i, h, p in t["features"])
    priv = "".join(f'<div class="card"><b>{h}</b><p>{p}</p></div>' for h, p in t["privacy_cards"])
    faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in t["faq"])
    privacy_href = "/politique-confidentialite.html" + ("" if lang == "fr" else "#en")
    og_alt = "\n".join(f'<meta property="og:locale:alternate" content="{T[l]["og_locale"]}">' for l in PATHS if l != lang)
    social = "".join(f'<a class="soc" href="{u}" rel="me noopener" target="_blank">{n}</a>' for n, u in SOCIAL)
    url = SITE + PATHS[lang]
    ld = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Organization", "@id": SITE + "/#org", "name": "MyMuslim Zen", "url": SITE + "/",
             "logo": SITE + "/assets/img/icon-512.png", "email": MAIL, "sameAs": [u for _, u in SOCIAL]},
            {"@type": "WebSite", "@id": SITE + "/#site", "name": "MyMuslim Zen", "url": SITE + "/",
             "inLanguage": list(PATHS), "publisher": {"@id": SITE + "/#org"}},
            {"@type": "WebPage", "@id": url + "#page", "url": url, "name": t["title"],
             "description": t["description"], "inLanguage": lang, "isPartOf": {"@id": SITE + "/#site"},
             "primaryImageOfPage": SITE + f"/assets/img/og-{lang}.jpg"},
            {"@type": "MobileApplication", "@id": SITE + "/#app", "name": "MyMuslim Zen",
             "operatingSystem": "Android", "applicationCategory": "LifestyleApplication",
             "description": t["description"], "inLanguage": list(PATHS),
             "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
             "screenshot": [SITE + f"/assets/img/{lang}-{n}.webp" for n, *_ in t["demo"]],
             "publisher": {"@id": SITE + "/#org"}},
            {"@type": "VideoObject", "name": fh, "description": fs,
             "thumbnailUrl": SITE + f"/assets/video/presentation-{lang}.webp",
             "contentUrl": SITE + f"/assets/video/presentation-{lang}.mp4",
             "uploadDate": VIDEO_DATE[lang], "inLanguage": lang,
             **({"embedUrl": "https://www.youtube.com/embed/Firk7viYgNs"} if lang == "fr" else {})},
        ]}, ensure_ascii=False).replace("</", "<\\/")

    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{'rtl' if rtl else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['description'])}">
<link rel="canonical" href="{SITE}{PATHS[lang]}">
{alt}
<meta property="og:type" content="website">
<meta property="og:title" content="{e(t['title'])}">
<meta property="og:description" content="{e(t['description'])}">
<meta property="og:url" content="{SITE}{PATHS[lang]}">
<meta property="og:site_name" content="MyMuslim Zen">
<meta property="og:image" content="{SITE}/assets/img/og-{lang}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(t['title'])}">
<meta property="og:locale" content="{t['og_locale']}">
{og_alt}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@mymuslimzen">
<meta name="twitter:title" content="{e(t['title'])}">
<meta name="twitter:description" content="{e(t['description'])}">
<meta name="twitter:image" content="{SITE}/assets/img/og-{lang}.jpg">
<meta name="theme-color" content="#07121a">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="data:image/svg+xml,{e('<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22><rect width=%2224%22 height=%2224%22 rx=%226%22 fill=%22%230d3b3f%22/><path d=%22M15.5 3.5a8.5 8.5 0 1 0 5 15.2A7 7 0 1 1 15.5 3.5Z%22 fill=%22%23e7c27a%22/></svg>')}" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<script type="application/ld+json">{ld}</script>
<link rel="stylesheet" href="/assets/site.css?v=7">
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<header><div class="wrap nav">
  <a class="brand" href="{PATHS[lang]}"><span class="logo">{LOGO}</span>MyMuslim Zen</a>
  <nav class="links" aria-label="{t['nav_label']}">
    <a href="#ia">{t['nav'][0]}</a><a href="#demo">{t['nav'][1]}</a><a href="#fonctions">{t['nav'][2]}</a><a href="#vie-privee">{t['nav'][3]}</a><a href="#faq">{t['nav'][4]}</a>
  </nav>
  <span class="sp"></span>
  <div class="lang" aria-label="{t['lang_label']}">{switch}</div>
  <a class="btn pri hide-sm" href="{mailto}">{t['cta_tester']}</a>
</div></header>

<main id="main">
<section class="hero"><div class="wrap hero-grid">
  <div class="hero-txt">
    <div class="eyebrow"><span class="dot"></span>{t['eyebrow']}</div>
    <h1>{t['h1']}</h1>
    <p class="lead">{t['lead']}</p>
    <div class="cta">
      <a class="btn pri lg" href="{mailto}">{t['cta_tester']}</a>
      <a class="btn lg" href="#demo">{t['cta_demo']}</a>
    </div>
    <div class="chips">{chips}</div>
    <div class="soon"><span class="gp" aria-hidden="true">▶</span>{t['soon']}</div>
  </div>
  <div class="hero-media">
    <div class="glow" aria-hidden="true"></div>
    <div class="phone">
      <video autoplay muted loop playsinline preload="metadata" poster="/assets/video/demo-{lang}.webp" aria-label="{e(t['video_alt'])}">
        <source src="/assets/video/demo-{lang}.mp4" type="video/mp4">
      </video>
    </div>
    <div class="float f1"><b>🎙️ {t['float1_t']}</b><span>{t['float1_s']}</span></div>
    <div class="float f2"><b>🔒 {t['float2_t']}</b><span>{t['float2_s']}</span></div>
    <p class="real">{t['video_note']}</p>
  </div>
</div></section>

<div class="wrap"><div class="stats">{stats}</div></div>

<section id="ia"><div class="wrap">
  <div class="eyebrow">{t['ai_eyebrow']}</div>
  <h2>{t['ai_h2']}</h2>
  <p class="sub">{t['ai_sub']}</p>
  <div class="aigrid">{ai_cards}</div>
  <div class="how">
    <div><h3>{t['how_h3']}</h3><ol class="steps">{steps}</ol></div>
    <div class="note"><b>{t['honest_t']}</b><p>{t['honest_p']}</p><p class="small">{t['cloud_p']}</p></div>
  </div>
</div></section>

{film}
<section id="demo" class="alt"><div class="wrap">
  <div class="eyebrow">{t['demo_eyebrow']}</div>
  <h2>{t['demo_h2']}</h2>
  <p class="sub">{t['demo_sub']}</p>
  <div class="demo">
    <div class="tabs" role="tablist" aria-label="{e(t['demo_h2'])}">{''.join(tabs)}</div>
    <div class="panes">{''.join(panes)}</div>
  </div>
</div></section>

<section id="fonctions"><div class="wrap">
  <div class="eyebrow">{t['feat_eyebrow']}</div>
  <h2>{t['feat_h2']}</h2>
  <p class="sub">{t['feat_sub']}</p>
  <div class="grid">{feats}</div>
</div></section>

<section id="vie-privee" class="alt"><div class="wrap">
  <div class="eyebrow">{t['priv_eyebrow']}</div>
  <h2>{t['priv_h2']}</h2>
  <p class="sub">{t['priv_sub'].replace('{link}', privacy_href)}</p>
  <div class="priv">{priv}</div>
</div></section>

<section id="testeur"><div class="wrap">
  <div class="band">
    <div><h2>{t['band_h2']}</h2><p>{t['band_p']}</p></div>
    <a class="btn pri lg" href="{mailto}">{t['band_cta']}</a>
  </div>
</div></section>

<section id="faq"><div class="wrap narrow">
  <div class="eyebrow">FAQ</div>
  <h2>{t['faq_h2']}</h2>
  <div class="faq">{faq}</div>
</div></section>
</main>

<footer><div class="wrap foot">
  <span>© 2026 MyMuslim Zen · {t['foot_tag']}</span>
  <span><a href="{privacy_href}">{t['foot_privacy']}</a> · <a href="mailto:{MAIL}">{t['foot_contact']}</a> · {switch}</span>
</div>
<div class="wrap foot social"><nav aria-label="{FOLLOW[lang]}"><span class="soc-t">{FOLLOW[lang]}</span>{social}</nav></div></footer>
<script src="/assets/site.js?v=6" defer></script>
</body>
</html>
"""


for lang, path in PATHS.items():
    out = ROOT / path.strip("/") / "index.html" if path != "/" else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(lang), encoding="utf-8", newline="\n")
    print("écrit", out.relative_to(ROOT))

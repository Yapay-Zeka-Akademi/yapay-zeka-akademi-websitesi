import html
import json
import math
import re
from pathlib import Path
from xml.etree import ElementTree as XML

root = Path(__file__).resolve().parents[1]
src = root / "src"
base = "https://yapayzekaakademi.com.tr/"
brand = "Yapay Zekâ Akademi"
categories = [
    ("İş Hayatında Yapay Zekâ", "AI at Work", "is-hayatinda-yapay-zeka", "#1d5fa8"),
    ("Kendi İşini Çöz", "Automate Your Own Work", "kendi-isini-coz", "#146449"),
    ("Fikirden Ürüne", "From Idea to Product", "fikirden-urune", "#674196"),
    (
        "Ürün ve Kod Değerlendirme",
        "Product and Code Review",
        "kod-degerlendirme",
        "#953e26",
    ),
    ("Mimari Değerlendirme", "Architecture Review", "mimari-degerlendirme", "#125866"),
]
data = {}
for n, block in enumerate((src / "articles.txt").read_text().strip().split("@")[1:], 1):
    head, *body = block.strip().splitlines()
    slug, tr, en = head.split("|")
    data[n] = (slug, [tr, en], body, sum(n > k for k in (6, 11, 16, 18)))
assert len(data) == 20
labels = (src / "figures.txt").read_text().splitlines()
links = [
    (4, 5),
    (3, 6),
    (2, 19),
    (1, 18),
    (1, 2),
    (11, 15),
    (8, 10),
    (7, 4),
    (11, 7),
    (8, 17),
    (6, 9),
    (14, 13),
    (12, 17),
    (12, 16),
    (11, 19),
    (17, 18),
    (13, 20),
    (16, 20),
    (15, 20),
    (17, 19),
]
refs = {
    1: (
        "OpenAI · Does ChatGPT tell the truth?",
        "https://help.openai.com/en/articles/8313428-does-chatgpt-tell-the-truth",
    ),
    7: (
        "Microsoft Learn · Power Query Folder",
        "https://learn.microsoft.com/en-us/power-query/connectors/folder",
    ),
    8: (
        "Microsoft Learn · Power Query PDF",
        "https://learn.microsoft.com/en-us/power-query/connectors/pdf",
    ),
    12: (
        "OWASP · Authorization",
        "https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html",
    ),
    16: (
        "AWS · Testing data recovery",
        "https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_backing_up_data_periodic_recovery_testing_data.html",
    ),
    19: (
        "Google SRE · Monitoring Distributed Systems",
        "https://sre.google/sre-book/monitoring-distributed-systems/",
    ),
    20: (
        "Martin Fowler · Strangler Fig",
        "https://martinfowler.com/bliki/StranglerFigApplication.html",
    ),
}
refs[3] = refs[1]
refs[18] = refs[16]


categories.extend(
    [
        ("Sektörel uygulamalar", "Industry guides", None, "#116452"),
        ("İş modelleri", "Business models", None, "#673e86"),
        (
            "Bir Yazılım Mimarının Gözünden",
            "Through a Software Architect’s Eyes",
            None,
            "#88431f",
        ),
        (
            "Hızlı Geliştirilen Kodun Ardında",
            "Behind Rapid AI Development",
            None,
            "#205471",
        ),
    ]
)
# Service, two relevant articles, and the three stages illustrated on each card.
case_info = [
    (0, 5, 31, "note check mail"),
    (1, 29, 32, "box filter note"),
    (1, 8, 34, "money note check"),
    (1, 7, 29, "note box check"),
    (1, 10, 37, "note clock truck"),
    (2, 12, 40, "mail calendar check"),
    (0, 2, 38, "note filter person"),
    (0, 4, 23, "note clock open"),
    (1, 22, 37, "money clock note"),
    (3, 17, 39, "note filter check"),
    (0, 5, 35, "note person box"),
    (0, 22, 36, "note cart mail"),
    (2, 41, 44, "person filter money"),
    (3, 23, 40, "cart filter money"),
    (0, 31, 36, "mail note clock"),
    (0, 4, 32, "note mail check"),
    (1, 9, 25, "mail check box"),
    (0, 6, 44, "note clock check"),
    (2, 14, 30, "cart note box"),
    (3, 10, 34, "money clock check"),
    (3, 33, 18, "shop lock note"),
    (4, 19, 15, "person clock chart"),
    (1, 11, 37, "mail filter check"),
    (0, 6, 45, "clock money calendar"),
    (3, 13, 39, "person filter box"),
    (3, 30, 17, "calendar clock check"),
    (3, 41, 4, "person lock note"),
    (3, 18, 20, "note sync open"),
    (3, 16, 44, "note sync check"),
]
questions = {}
new_icons = {}
for i, raw in enumerate((src / "cases.txt").read_text().split("@")[1:]):
    n = i + 21
    first, lead, steps, *paragraphs, quiz = raw.strip().splitlines()
    slug, title, english = first.split("|")
    assert quiz.startswith("?") and all(
        x.count("|") == 1 for x in [lead, steps, *paragraphs, quiz]
    )
    data[n] = (
        slug,
        [title, english],
        [lead, *paragraphs],
        5 + (n >= 31) + (n >= 39) + (n >= 45),
    )
    labels.append(str(n) + "|" + steps)
    questions[n] = quiz[1:].split("|")
    service, a, b, icons = case_info[i]
    links.append((a, b))
    new_icons[n] = icons
# Later additions: category, related service, two relevant articles, icons.
extra_info = [
    (0, 0, 3, 1, "note filter check"),
    (0, 0, 32, 36, "note person check"),
    (1, 1, 7, 37, "mail note check"),
    (4, 4, 19, 20, "note chart calendar"),
]
service = {}
for i, raw in enumerate((src / "extra.txt").read_text().split("@")[1:]):
    n = i + 50
    first, lead, steps, *paragraphs, quiz = raw.strip().splitlines()
    slug, title, english = first.split("|")
    assert quiz.startswith("?") and all(
        x.count("|") == 1 for x in [lead, steps, *paragraphs, quiz]
    )
    k, service[n], a, b, icons = extra_info[i]
    data[n] = (slug, [title, english], [lead, *paragraphs], k)
    labels.append(str(n) + "|" + steps)
    questions[n] = quiz[1:].split("|")
    links.append((a, b))
    new_icons[n] = icons
assert len({item[0] for item in data.values()}) == len(data) == 53


def author(n):
    return "İbrahim Yıldız" if 39 <= n < 50 else None
refs[40] = (
    "Stripe · Idempotent requests",
    "https://docs.stripe.com/api/idempotent_requests",
)
refs[41] = refs[12]
refs[42] = refs[19]


refs[47] = refs[12]
refs[49] = (
    "Google SRE · Canarying Releases",
    "https://sre.google/workbook/canarying-releases/",
)


def chapters(n):
    return range(39, 45) if n < 45 else range(45, 50)


def part(n):
    seq = chapters(n)
    return f"{n - seq.start + 1}/{len(seq)}"


def series(n):
    if not 39 <= n < 50:
        return ""
    items = []
    for j in chapters(n):
        slug, titles, *_ = data[j]
        items.append(
            f'<li><strong aria-current="page">{titles[lang]}</strong></li>'
            if n == j
            else f'<li><a href="{slug}.html">{titles[lang]}</a></li>'
        )
    return f'<details class="series"><summary>{tr("Kıyı Kahve · Bölüm", "Kıyı Coffee · Part")} {part(n)} · {tr("Tüm bölümler", "All parts")}</summary><ol>{"".join(items)}</ol></details>'


def case_end(n):
    question, answer = questions[n][lang].split(";")
    content = f'<section class="case"><small>{tr("Siz olsanız", "Your turn")}</small><h3>{question}</h3><details><summary>{tr("Yanıtı göster", "Show answer")}</summary><p>{answer}</p></details></section>'
    if 39 <= n < 50:
        content += '<nav class="sequence">'
        for j, label in [
            (n - 1, tr("← Önceki bölüm", "← Previous part")),
            (n + 1, tr("Sonraki bölüm →", "Next part →")),
        ]:
            if j in chapters(n):
                content += f'<a href="{data[j][0]}.html"><b>{label}</b><br>{data[j][1][lang]}</a>'
        content += "</nav>"
    return [content]


def tr(a, b):
    return (a, b)[lang]


def figure(n):
    color = categories[data[n][3]][3]
    names = labels[n - 1].split("|")[lang + 1].split(";")
    charts = {
        3: ([6, 4], "%"),
        7: ([20, 15, 10], tr(" satır", " rows")),
        11: ([200, 90, 60, 50], tr(" dk", " min")),
        15: ([17, 4.2, 2.6], " TL"),
        17: ([1000, 900, 1000], " TL"),
        19: ([13.3, 200], tr(" / sn", " / s")),
        20: ([9, 4, 2], tr(" gün", " days")),
    }
    caption = {
        3: tr("İade oranı", "Return rate"),
        6: tr("Bir yanıt için toplam emek", "Work per reply"),
        7: tr("Dosya başına kayıt", "Rows per file"),
        11: tr("Aylık zaman hesabı", "Monthly time budget"),
        15: tr("Rezervasyon başına maliyet", "Cost per booking"),
        17: tr("İndirim öncesi ve sonrası", "Before and after discount"),
        19: tr("Saniyede sayfa görüntüleme", "Page views per second"),
        20: tr("Bölge eklemek için geçen süre", "Time to add a zone"),
    }.get(n, tr("Örnek akış", "Sample workflow"))
    if n == 6:
        parts = []
        for i, (name, values) in enumerate(zip(names, [(5, 18, 5, 2), (7, 4, 8, 3)])):
            x, y = 132, 82 + i * 67
            parts.append(f'<text x="31" y="{y + 25}">{name}</text>')
            for j, v in enumerate(values):
                bg = ["#417091", "#1d5fa8", "#f6bf56", "#dce5ec"][j]
                fg = "white" if j < 2 else "#12355b"
                parts.append(
                    f'<rect x="{x}" y="{y}" width="{v * 14 - 2}" height="38" rx="4" fill="{bg}"/><text x="{x + v * 7 - 1}" y="{y + 26}" fill="{fg}" text-anchor="middle">{v}</text>'
                )
                x += v * 14
            parts.append(
                f'<text x="610" y="{y + 25}" text-anchor="end">{sum(values)}</text>'
            )
        for j, (x, c, txt) in enumerate(
            zip(
                [32, 194, 322, 462],
                ["#417091", "#1d5fa8", "#f6bf56", "#dce5ec"],
                tr(
                    ["Hazırlık", "Taslak", "Kontrol", "Düzeltme"],
                    ["Preparation", "Draft", "Review", "Edits"],
                ),
            )
        ):
            parts.append(
                f'<rect x="{x}" y="225" width="18" height="18" rx="4" fill="{c}"/><text x="{x + 25}" y="242">{txt}</text>'
            )
        alt = tr(
            "Bir yanıt için harcanan süre 30 dakikadan 22 dakikaya düştü.",
            "Total time per reply fell from 30 minutes to 22.",
        )
        caption += tr(" (dakika)", " (minutes)")
        return f'<svg viewBox="0 0 640 278" role="img" aria-label="{alt}"><rect width="640" height="278" fill="#f0f5f8"/><path d="M32 41h26" stroke="#d28c17" stroke-width="6"/><text x="73" y="49">{caption}</text>{"".join(parts)}</svg>'
    parts = []
    if n in charts:
        vals, unit = charts[n]
        for i, (name, v) in enumerate(zip(names, vals)):
            y = 74 + int((i + 0.5) * 180 / len(vals))
            vstr = str(v) if lang else str(v).replace(".", ",")
            label = unit + vstr if not lang and unit == "%" else vstr + unit
            names[i] = name + " " + label
            parts.append(
                f'<text x="32" y="{y + 7}">{name}</text><rect x="200" y="{y - 14}" width="265" height="28" fill="#dce5ec" rx="5"/><rect x="200" y="{y - 14}" width="{265 * v / max(vals)}" height="28" fill="{color if i != 1 else "#dd9623"}" rx="5"/><text x="606" y="{y + 7}" text-anchor="end">{label}</text>'
            )
    else:
        icons = {
            "note": "M-20 -27H20V27H-20Z M-10 -12H10 M-10 0H10 M-10 12H2",
            "clock": "M0 -24A24 24 0 1 0 .1 -24 M0 -14V0L11 8",
            "open": "M-22 0H22 M0 -22V22",
            "check": "M-21 1L-6 16L23 -16",
            "person": "M0 -24A10 10 0 1 0 .1 -24 M-22 23Q0 -10 22 23",
            "lock": "M-19 -3H19V23H-19Z M-12 -3V-14A12 12 0 0 1 12 -14V-3 M0 7V13",
            "filter": "M-24 -20H24L5 1V20L-5 24V1Z",
            "box": "M-24 -12L0 -24L24 -12V13L0 25L-24 13Z M-24 -12L0 0L24 -12 M0 0V25",
            "mail": "M-25 -17H25V17H-25Z M-25 -17L0 3L25 -17",
            "money": "M-26 -17H26V17H-26Z M0 -8A8 8 0 1 0 .1 -8",
            "sync": "M-21 -6A22 22 0 0 1 18 -13L22 -6H6 M21 6A22 22 0 0 1 -18 13L-22 6H-6",
        }
        icons.update(
            {
                "cart": "M-25 -20H-18L-10 9H18L25 -12H-15 M-6 20h1 M15 20h1",
                "truck": "M-26 11V-16H6V11H-26 M6 -8H18L26 2V11H6 M-19 17a5 5 0 1 0 10 0a5 5 0 1 0 -10 0 M10 17a5 5 0 1 0 10 0a5 5 0 1 0 -10 0",
                "calendar": "M-23 -17H23V23H-23Z M-12 -25V-10 M12 -25V-10 M-23 -4H23 M-9 9l6 6 13 -12",
                "chart": "M-24 -20V21H24 M-15 9L-4 -5L5 0L21 -21 M9 -21H21V-9",
                "shop": "M-25 -4L-17 -21H17L25 -4Z M-20 0V21H20V0 M-6 21V8H6V21",
            }
        )
        seq = {
            **new_icons,
            1: "note clock open",
            2: "note check person box",
            4: "note filter lock",
            5: "box money note",
            8: "mail filter note",
            9: "mail note person",
            10: "note box mail",
            12: "clock check lock",
            13: "sync clock open",
            14: "filter sync lock check",
            16: "person lock sync",
            18: "person box sync",
        }[n].split()
        for i, (name, key) in enumerate(zip(names, seq)):
            x = (i + 0.5) * 640 / len(names)
            if i:
                parts.append(
                    f'<path d="M{x - 640 / len(names) + 58} 136H{x - 58}l-8 -7m8 7l-8 7" stroke="{color}" stroke-width="3" fill="none"/>'
                )
            parts.append(
                f'<g transform="translate({x} 136)"><circle r="46" fill="{color if i != 1 else "#f6bf56"}"/><path d="{icons[key]}" stroke="{"white" if i != 1 else "#12355b"}" fill="none" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/><text y="92" text-anchor="middle">{name}</text></g>'
            )
    if 39 <= n < 50:
        caption = tr("Kıyı Kahve · Bölüm ", "Kıyı Coffee · Part ") + part(n)
    alt = caption + " · " + " → ".join(names)
    return f'<svg viewBox="0 0 640 278" role="img" aria-label="{alt}"><rect width="640" height="278" fill="#f0f5f8"/><path d="M32 41h26" stroke="#d28c17" stroke-width="6"/><text x="73" y="49">{caption}</text>{"".join(parts)}</svg>'


def page(num, content, special=None):
    slug, title, desc = special or (
        "index",
        "Blog",
        tr("Yapay zekâ için uygulamalı rehberler", "Practical AI guides"),
    )
    if num:
        slug, titles, body, _ = data[num]
        title = titles[lang]
        desc = body[0].split("|")[lang]
    path = "" if slug == "index" else slug + ".html"
    url = base + "blog/" + code + "/" + path
    head = f'''<!doctype html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | {brand}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{"article" if num else "website"}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{base}images/etkinlik-salon.jpg">
<link rel="stylesheet" href="../../fonts/fonts.css">
<link rel="stylesheet" href="../blog.css">'''
    for hreflang in ["tr", "en", "x-default"]:
        head += f'\n<link rel="alternate" hreflang="{hreflang}" href="{base}blog/{"en" if hreflang == "en" else "tr"}/{path}">'
    if num:
        schema = {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": title,
            "description": desc,
            "author": {"@type": "Person", "name": author(num)}
            if author(num)
            else {"@type": "Organization", "name": brand},
            "inLanguage": code,
            "mainEntityOfPage": url,
        }
        head += (
            '\n<script type="application/ld+json">'
            + json.dumps(schema, ensure_ascii=False)
            + "</script>"
        )
    elif not special:
        head += '\n<script defer src="../blog.js"></script>'
    other = tr("en", "tr")
    out = f'''{head}
</head>
<body>
<header><div class="wrap row"><a class="brand" href="{home}index.html">{brand}</a>
<nav><a href="{home}index.html#paketler">{tr("Eğitimler", "Training")}</a><a href="{home}index.html#danismanlik">{tr("Danışmanlık", "Consulting")}</a><a href="index.html">Blog</a><a href="{home}index.html#iletisim">{tr("İletişim", "Contact")}</a><a class="language" lang="{other}" hreflang="{other}" href="../{other}/{slug}.html">{other.upper()}</a></nav></div></header>
<main>{content}</main>
<footer><div class="wrap row"><a href="{home}index.html">{brand}</a><a href="mailto:egitim@yapayzekaakademi.com.tr">egitim@yapayzekaakademi.com.tr</a><a href="{home}kvkk-ve-gizlilik.html">{tr("KVKK ve gizlilik", "Privacy and KVKK")}</a></div></footer>
</body></html>'''
    (root / code / (slug + ".html")).write_text(out + "\n")


def load_sections(file):
    return {
        int(lines[0]): lines[1:]
        for chunk in (src / file).read_text().split("@")[1:]
        if (lines := chunk.strip().splitlines())
    }


practice = load_sections("practice.txt")
workshop = load_sections("workshop.txt")

field = load_sections("field.txt")


def field_notes(n):
    heading, first, second, topic, risk, evidence = [
        s.split("|")[lang] for s in field[n]
    ]
    return [
        "#" + heading,
        first,
        second,
        "#" + tr("Kendi örneğiniz için çalışma notu", "A worksheet for your example"),
        tr(
            "Aşağıdaki üç satırı kendi işinizden bir örnekle yeniden yazın: işi sınırlandırın, yanlış bir kararın en yakın sonucunu belirtin ve gerçekten açıp bakabileceğiniz kaydı seçin.",
            "Rewrite these three entries with an example from your own work: scope the task, name the immediate consequence of a bad decision and choose a record you can actually open.",
        ),
        f"<dl><dt>{tr('İncelenen konu', 'Subject')}</dt><dd>{topic}</dd><dt>{tr('Kaçınmak istediğimiz sonuç', 'Outcome to avoid')}</dt><dd>{risk}</dd><dt>{tr('Kontrol kaynağı', 'Verification source')}</dt><dd>{evidence}</dd></dl>",
    ]


def exercises(n, k):
    title, lead, *cases = [s.split("|")[lang] for s in practice[n]]
    assert len(cases) == 12
    lines = [
        "#" + title,
        lead,
        tr(
            "Aşağıdaki her örnekte önce elinizdeki bilgiyi okuyun. İki seçenekten birini seçip gerekçenizi bir cümlede yazın. Ardından çözümü açın. Farklı bir cevap verdiyseniz kararınızı değiştirecek en küçük ek bilgiyi not edin.",
            "Read each observation, choose an option and write down your reasoning before opening the answer. If you chose differently, identify the smallest piece of evidence that would change your mind.",
        ),
    ]
    for i in range(3):
        fact, wrong, right, why = cases[i * 4 : i * 4 + 4]
        order = (n + i) % 2
        options = [right, wrong] if order == 0 else [wrong, right]
        lines.append(f"""<section class="case"><small>{tr("Örnek", "Case")} {i + 1} / 3</small><h3>{fact}</h3>
<ol type="A"><li>{options[0]}</li><li>{options[1]}</li></ol>
<details><summary>{tr("Çözümü incele", "See reasoning")}</summary><p><strong>{"AB"[order]} · {right}</strong></p><p>{why}</p></details></section>""")
    if n in (1, 7, 12, 17, 19):
        lines += ["#" + workshop[k + 1][0].split("|")[lang]] + [
            s.split("|")[lang] for s in workshop[k + 1][1:]
        ]
    return lines + field_notes(n)


def article(n):
    slug, title, body, k = data[n]
    cat = categories[k]
    target = (
        service[n]
        if n in service
        else case_info[n - 21][0]
        if n in questions
        else k
    )
    related = categories[target]
    blocks = []
    anchors = []
    num = 0
    for line in body[1:]:
        tag = line[0]
        s = html.escape((line[1:] if tag in "#>:~" else line).split("|")[lang])
        if tag == "#":
            num += 1
            anchors.append(f'<li><a href="#s{num}">{s}</a></li>')
            blocks.append(f'<h2 id="s{num}">{s}</h2>')
        elif tag == ">":
            blocks.append(f"<blockquote>{s}</blockquote>")
        elif tag == "~":
            before, after = s.split("~")
            blocks.append(
                f'<div class="sample"><b>{tr("Önce", "Before")}</b><code>{before}</code><b>{tr("Sonra", "After")}</b><code>{after}</code></div>'
            )
        elif tag == ":":
            rows = []
            for i, r in enumerate(s.split("/")):
                cell = "td" if i else "th"
                rows.append(
                    "<tr>"
                    + "".join(f"<{cell}>{v}</{cell}>" for v in r.split(";"))
                    + "</tr>"
                )
            blocks.append(
                '<div class="table"><table>' + "".join(rows) + "</table></div>"
            )
        else:
            blocks.append(f"<p>{s}</p>")
    for section in case_end(n) if n in questions else exercises(n, k):
        if section.startswith("#"):
            num += 1
            anchors.append(f'<li><a href="#s{num}">{section[1:]}</a></li>')
            blocks.append(f'<h2 id="s{num}">{section[1:]}</h2>')
        elif section.startswith("<"):
            blocks.append(section)
        else:
            blocks.append(f"<p>{html.escape(section)}</p>")
    content = "\n".join(blocks)
    mins = math.ceil(len(re.sub("<[^>]*>", " ", content).split()) / 185)
    meta = f'<span class="cat">{cat[lang]}</span> · {mins} ' + tr(
        "dk okuma", "min read"
    )
    if 39 <= n < 50:
        meta += tr(" · Bölüm ", " · Part ") + part(n)
    summary = body[0].split("|")[lang]
    card = f'''<a data-cat="{k}" style="--accent:{cat[3]}" href="{slug}.html">{figure(n)}<div><small>{meta}</small><h2>{title[lang]}</h2><p>{summary}</p><b>{tr("Yazıyı oku", "Read article")} →</b></div></a>'''
    more = "".join(
        f'<p><a href="{data[j][0]}.html">{data[j][1][lang]} →</a></p>'
        for j in links[n - 1]
    )
    ref = (
        f'<p>{tr("Ek okuma", "Further reading")} · <a href="{refs[n][1]}">{refs[n][0]}</a></p>'
        if n in refs
        else ""
    )
    page(
        n,
        f'''<article style="--accent:{cat[3]}">
<nav class="crumb"><a href="{home}index.html">{tr("Ana sayfa", "Home")}</a> / <a href="index.html">Blog</a> / {cat[lang]}</nav>
<h1>{title[lang]}</h1>
<p class="lead">{summary}</p>
<p>{author(n) + " · " if author(n) else ""}{brand} · {meta}</p>
{series(n)}
<figure>{figure(n)}</figure>
<aside><strong>{tr("Bu yazıda", "In this article")}</strong><ol>{"".join(anchors)}</ol></aside>
{content}
{ref}
<section class="cta"><small>{tr("İlgili eğitim" if target < 3 else "İlgili danışmanlık", "Related training" if target < 3 else "Related consulting")}</small><h2>{related[lang]}</h2><a href="{home}{related[2]}.html">{tr("Ayrıntıları inceleyin", "Explore the service")} →</a></section>
<h2>{tr("İlgili yazılar", "Related articles")}</h2>{more}
<a href="index.html">← {tr("Tüm yazılar", "All articles")}</a>
</article>''',
    )
    return card


def glossary():
    blocks, count, is_open = [], 0, False
    for line in (src / "glossary.txt").read_text().strip().splitlines():
        if line[0] in "#!":
            if is_open:
                blocks.append("</dl>")
                is_open = False
            text = html.escape(line[1:].split("|")[lang])
            blocks.append(
                f"<h2>{text}</h2>" if line[0] == "#" else f"<p><small>{text}</small></p>"
            )
            continue
        if not is_open:
            blocks.append("<dl>")
            is_open = True
        *text, refs_ = line.split("|")
        assert len(text) == 4, line
        term, meaning = html.escape(text[lang]), html.escape(text[2 + lang])
        more = " · ".join(
            f'<a href="{data[int(j)][0]}.html">{data[int(j)][1][lang]}</a>'
            for j in refs_.split(",")
            if j
        )
        if more:
            meaning += f'<br><small>{tr("Geçtiği yazılar", "Where it appears")}: {more}</small>'
        blocks.append(f"<dt>{term}</dt><dd>{meaning}</dd>")
        count += 1
    blocks.append("</dl>")
    lead = tr(
        f"Blogda ve eğitimlerde karşılaşacağınız {count} terimin sade açıklaması. Çoğu terimin altında, konunun örnekle anlatıldığı yazıları bulursunuz.",
        f"Plain explanations of {count} terms you will meet in the blog and our training. Under most terms you will find the articles that show them with an example.",
    )
    page(
        0,
        f'''<article style="--accent:#1d5fa8">
<nav class="crumb"><a href="{home}index.html">{tr("Ana sayfa", "Home")}</a> / <a href="index.html">Blog</a> / {tr("Sözlük", "Glossary")}</nav>
<h1>{tr("Terimler sözlüğü", "Glossary")}</h1>
<p class="lead">{lead}</p>
{"".join(blocks)}
<p><a href="index.html">← {tr("Tüm yazılar", "All articles")}</a></p>
</article>''',
        ("sozluk", tr("Terimler sözlüğü", "Glossary"), lead),
    )


for lang, code in enumerate(["tr", "en"]):
    home = tr("../../", "../../en/")
    cards = {n: article(n) for n in data}
    buttons = "".join(
        f'<button data-filter="{i}" aria-pressed="false">{cat[lang]}</button>'
        for i, cat in enumerate(categories)
    )
    starts = "".join(
        f'<a href="{data[j][0]}.html"><small>{len(chapters(j))} {tr("bölüm", "parts")}</small> {categories[data[j][3]][lang]} →</a>'
        for j in (39, 45)
    )
    page(
        0,
        f"""<div class="wrap">
<section class="intro"><b>{brand} / Blog</b><h1>{tr("Yapay zekâ iş başında", "AI on the job")}</h1>
<p class="lead">{tr("53 yazıda günlük işler, sektör örnekleri ve yazılım kararları. Kıyı Kahve’nin hikâyesini iki seride okuyun.", "53 articles on everyday work, industry examples and software decisions. Follow Kıyı Coffee across two series.")}</p><nav class="starts">{starts}<a href="sozluk.html">{tr("Terimler sözlüğü", "Glossary")} →</a></nav></section>
<div class="filters" hidden><button data-filter="all" aria-pressed="true">{tr("Tümü", "All")}</button>{buttons}</div>
<div class="cards">{"".join(cards[i] for i in [39, 45, *range(50, 54), *range(21, 39), *range(40, 45), *range(46, 50), *range(1, 21)])}</div></div>""",
    )
    glossary()
sitemap = XML.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
for folder in ["", "en", "blog", "blog/tr", "blog/en"]:
    for p in sorted((root.parent / folder).glob("*.html")):
        if p.name == "404.html":
            continue
        path = p.relative_to(root.parent).as_posix().removesuffix("index.html")
        XML.SubElement(XML.SubElement(sitemap, "url"), "loc").text = base + path
XML.indent(sitemap)
XML.ElementTree(sitemap).write(
    root.parent / "sitemap.xml", encoding="utf-8", xml_declaration=True
)

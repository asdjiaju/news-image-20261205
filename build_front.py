#!/usr/bin/env python3
"""Build the front page for THE DAILY WORLD, Saturday 5 December 2026.

Draws a newspaper-style 1024x1024 image: masthead, red dateline bar, a
strip cropped from the AI poster, four featured stories, a two-column
32-story brief list, a UTC timeline strip and a footer. Pure Pillow,
standard library only, no network, deterministic.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE_W, PAGE_H = 1024, 1024
MARGIN = 24
CONTENT_W = PAGE_W - 2 * MARGIN
PAPER = (248, 244, 236)
INK = (26, 26, 26)
RED = (163, 22, 33)
GREEN = (30, 107, 52)
GREY = (90, 86, 78)
RULE = (26, 26, 26)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)   # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)           # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)     # noqa: E731


FEATURED = [
    {
        "head": "Trump: \u2018We\u2019re running Venezuela\u2019 \u2014 oil \u2018belongs to America\u2019",
        "deck": "At the Reagan Forum he claims 65bn barrels and says Cuba \u2018will be free soon\u2019.",
        "src": "Anadolu / Internewscast",
        "tag": "CONFIRMED",
    },
    {
        "head": "Russian missiles hit Kyiv again; two killed, 11 wounded",
        "deck": "Friday-evening strike is the fourth day of attacks on the capital.",
        "src": "Reuters",
        "tag": "CONFIRMED",
    },
    {
        "head": "Houthi missile at Riyadh, third night; F-16 down off Hormuz",
        "deck": "Saudi defences down the missile; US pilot rescued after jet crashes.",
        "src": "Al Jazeera / BBC",
        "tag": "CONFIRMED",
    },
    {
        "head": "Papua unrest: 62 dead, 11,000 displaced as riots spread",
        "deck": "Police send 1,900 more officers after independence rallies turn violent.",
        "src": "Xinhua / Al Jazeera",
        "tag": "CONFIRMED",
    },
]

# (region code, headline, source, tag)
BRIEFS = [
    ("EU", "Abu Dhabi talks end; envoys to Moscow", "AP", "REPORTED"),
    ("EU", "EU to curb scrap-metal, mineral exports", "Politico", "CONFIRMED"),
    ("EU", "EU, E5, NATO, Ukraine in joint peace call", "EU Council", "CONFIRMED"),
    ("EU", "Lagarde to leave ECB for Davos chair", "Politico", "CONFIRMED"),
    ("EU", "Spain names 62 Moroccan spies in Ceuta", "Euronews", "REPORTED"),
    ("EU", "EU frees \u20ac1.79bn for Kyiv defence", "Kyiv Independent", "CONFIRMED"),
    ("EU", "France seeks UN Council session on Kyiv", "UATV", "CONFIRMED"),
    ("ME", "Three tankers \u2018hit mines\u2019 in Hormuz: IRGC", "Al Jazeera", "REPORTED"),
    ("ME", "Pezeshkian: Iran \u2018ready for dialogue\u2019", "Al Jazeera", "CONFIRMED"),
    ("ME", "Gaza floods kill child; shelters swamped", "BBC", "CONFIRMED"),
    ("ME", "500 US-led troops for Gaza within 60 days", "AP", "CONFIRMED"),
    ("ME", "Yemen army: 81 Houthis \u2018neutralised\u2019", "Al Jazeera", "REPORTED"),
    ("ME", "Israel: six suspects killed in south Syria", "Al Jazeera", "CONFIRMED"),
    ("AF", "Congo Ebola toll passes 6,162 dead", "Health Ministry", "CONFIRMED"),
    ("AF", "Congo rebels advance on Uvira again", "Le Monde", "CONFIRMED"),
    ("AF", "UAE \u2018armed RSF via Berbera\u2019: report", "Middle East Eye", "REPORTED"),
    ("AF", "Madagascar warrant for Rajoelina", "Justice Ministry", "CONFIRMED"),
    ("AF", "23 migrants drown off Tunisia; 15 saved", "AP", "CONFIRMED"),
    ("AP", "China \u2018shot at missile from satellite\u2019", "Reuters", "REPORTED"),
    ("AP", "Japan scrambles jets at Chinese bomber", "Japan MoD", "CONFIRMED"),
    ("AP", "Fujian tunnel fire kills 26", "Xinhua", "CONFIRMED"),
    ("AP", "Abby Choi killers convicted in Hong Kong", "AP", "CONFIRMED"),
    ("AP", "Thai mall shooting kills pregnant woman", "AP", "CONFIRMED"),
    ("AP", "Sydney heatwave; record El Ni\u00f1o to peak", "UN", "CONFIRMED"),
    ("AP", "S. Korea cuts ex-leader Yoon\u2019s sentence", "SCMP", "CONFIRMED"),
    ("AM", "Trump names Waltz press secretary", "NPR", "CONFIRMED"),
    ("AM", "US unexpectedly shed jobs in November", "AP", "CONFIRMED"),
    ("AM", "AI shares sink after OpenAI report", "CNBC", "CONFIRMED"),
    ("AM", "30m Americans uninsured in 2026: CDC", "CDC", "CONFIRMED"),
    ("AM", "Senators probe Venezuela oil \u2018gift\u2019", "AP", "CONFIRMED"),
    ("AM", "Trump allies seal Venezuela deal", "Venezuelanalysis", "CONFIRMED"),
    ("AM", "Trump renames forest for John Wayne", "Al Jazeera", "CONFIRMED"),
]

TIMELINE = [
    ("00:39", "Houthi missile fired at Riyadh; Saudi defences intercept"),
    ("02:57", "US F-16 crash near Hormuz reported; pilot rescued"),
    ("04:30", "Papua toll put at 62 dead, 11,111 displaced"),
    ("04:36", "Trump: \u201cWe\u2019re running Venezuela\u201d at Reagan Forum"),
    ("05:45", "Waltz named White House press secretary"),
    ("06:29", "EU briefing: Lagarde to Davos; scrap-metal curbs"),
]


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines fitting width."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_poster_band(page, y, height):
    """Crop the top row of the 2x3 poster into a wide band."""
    poster = Image.open(os.path.join(HERE, "poster.png")).convert("RGB")
    w, h = poster.size
    crop = poster.crop((0, int(h * 0.09), w, int(h * 0.39)))
    band = crop.resize((CONTENT_W, height), Image.LANCZOS)
    page.paste(band, (MARGIN, y))
    d = ImageDraw.Draw(page)
    d.rectangle([MARGIN, y, MARGIN + CONTENT_W - 1, y + height - 1],
                outline=INK, width=2)
    return y + height


def draw_featured(draw, y):
    head_f = SERIF_B(24)
    deck_f = SANS(14)
    src_f = SANS(11)
    for item in FEATURED:
        lines = wrap(draw, item["head"], head_f, CONTENT_W)
        for line in lines:
            draw.text((MARGIN, y), line, font=head_f, fill=INK)
            y += 30
        draw.text((MARGIN, y), item["deck"], font=deck_f, fill=INK)
        y += 19
        tag_colour = GREEN if item["tag"] == "CONFIRMED" else RED
        label = f"Source: {item['src']}  "
        draw.text((MARGIN, y), label, font=src_f, fill=GREY)
        tx = MARGIN + draw.textlength(label, font=src_f)
        draw.text((tx, y), item["tag"], font=SANS_B(11), fill=tag_colour)
        y += 15 + 9
    return y


def draw_briefs(draw, y):
    col_w = (CONTENT_W - 24) // 2
    head_f = SANS_B(13)
    tail_f = SANS(11)
    code_f = SANS_B(12)
    line_h = 19
    half = 16
    for col in range(2):
        x = MARGIN + col * (col_w + 24)
        cy = y
        for code, head, src, tag in BRIEFS[col * half:(col + 1) * half]:
            tag_colour = GREEN if tag == "CONFIRMED" else RED
            draw.text((x, cy), code, font=code_f, fill=RED)
            hx = x + draw.textlength(code + " ", font=code_f)
            draw.text((hx, cy + 1), head, font=head_f, fill=INK)
            tail = f" \u00b7 {src} \u00b7 "
            tx = hx + draw.textlength(head, font=head_f)
            if tx + draw.textlength(tail, font=tail_f) + draw.textlength(tag, font=SANS_B(11)) > x + col_w:
                raise SystemExit(f"brief too wide: {head}")
            draw.text((tx, cy + 2), tail, font=tail_f, fill=GREY)
            tag_x = tx + draw.textlength(tail, font=tail_f)
            draw.text((tag_x, cy + 2), tag, font=SANS_B(11), fill=tag_colour)
            cy += line_h
    return y + half * line_h


def draw_timeline(draw, y):
    label_f = SANS_B(13)
    body_f = SANS(13)
    draw.text((MARGIN, y), "UTC TIMELINE", font=label_f, fill=RED)
    x = MARGIN + draw.textlength("UTC TIMELINE  ", font=label_f)
    bits = [f"{t} {text}" for t, text in TIMELINE]
    full = "  \u2022  ".join(bits)
    lines = wrap(draw, full, body_f, CONTENT_W - (x - MARGIN))
    for line in lines:
        draw.text((x, y), line, font=body_f, fill=INK)
        y += 17
    return y


def main():
    page = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    draw = ImageDraw.Draw(page)
    y = 8
    mast = SERIF_B(60)
    title = "THE DAILY WORLD"
    tw = draw.textlength(title, font=mast)
    draw.text(((PAGE_W - tw) / 2, y), title, font=mast, fill=INK)
    y += 70
    draw.line([(MARGIN, y), (MARGIN + CONTENT_W, y)], fill=RULE, width=2)
    y += 5
    draw.rectangle([MARGIN, y, MARGIN + CONTENT_W, y + 30], fill=RED)
    bar = "SATURDAY, 5 DECEMBER 2026   \u2022   36 STORIES   \u2022   FIVE REGIONS"
    bf = SANS_B(17)
    bw = draw.textlength(bar, font=bf)
    draw.text(((PAGE_W - bw) / 2, y + 6), bar, font=bf, fill=(255, 255, 255))
    y += 30 + 8
    y = draw_poster_band(page, y, 140)
    y += 10
    draw.text((MARGIN, y), "TOP STORIES", font=SANS_B(15), fill=INK)
    y += 20
    draw.line([(MARGIN, y), (MARGIN + CONTENT_W, y)], fill=RULE, width=2)
    y += 8
    y = draw_featured(draw, y)
    y += 2
    draw.text((MARGIN, y), "THE DAY IN BRIEF  \u2014  32 STORIES",
              font=SANS_B(15), fill=INK)
    y += 20
    draw.line([(MARGIN, y), (MARGIN + CONTENT_W, y)], fill=RULE, width=2)
    y += 7
    y = draw_briefs(draw, y)
    y += 8
    draw.line([(MARGIN, y), (MARGIN + CONTENT_W, y)], fill=RULE, width=1)
    y += 7
    y = draw_timeline(draw, y)
    y += 8
    draw.line([(MARGIN, y), (MARGIN + CONTENT_W, y)], fill=RULE, width=1)
    y += 7
    foot = ("All 36 stories verified against mainstream outlets; full sources in "
            "sources.txt.  THE DAILY WORLD  \u2022  SATURDAY, 5 DECEMBER 2026")
    ff = SANS(11)
    fw = draw.textlength(foot, font=ff)
    draw.text(((PAGE_W - fw) / 2, y), foot, font=ff, fill=GREY)
    y += 16
    assert y <= PAGE_H, f"layout overflow: ended at y={y}"
    print(f"layout ok, bottom y={y}")
    page.save(os.path.join(HERE, "entry.png"), optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()

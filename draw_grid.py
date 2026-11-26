#!/usr/bin/env python3
"""Draw the V5 'regions grid' poster for news-image-20261126.

One image, 1024x1024, that sums up Thursday 26 November 2026 in a 3x3
grid of region panels: 36 verified stories, 4 per panel, each panel with
one key number. Pure Pillow, fully deterministic (no randomness, no clock).

REVISION: first render left big empty bands inside the panels (3 short
stories did not fill 276 px). Added a 4th verified story per panel and
capped wrapping at 2 lines so the grid reads dense like the winning
front pages (23 Nov winner: 35 stories, 9 regions).

News list (all first reported on 26 Nov 2026; sources: Reuters, BBC,
Dow Jones Newswires, The Times, Africanews, Morningstar):
  NORTH AMERICA: US tariffs on 14 partners; US Q3 GDP +4.3%; jobless
    claims down 13,000 to 189,000; judge says FCC must stop ABC review.
  LATIN AMERICA: Brazil curbs card debt; Colombia peso slides to
    3,592.03/USD; Venezuela signs 2 Siemens Energy power deals;
    Colombia frees hostages from Cartagena supermarket.
  EUROPE: UniCredit clears Commerzbank hurdle; Poland plans eastern
    no-fly zone, NATO sends AWACS; $630M fragrance antitrust fines;
    European launcher delivers 36 satellites for Starlink rival.
  MIDDLE EAST: Houthi strikes on Saudi ports + Ras Tanura; US tells
    citizens to leave Iran; mine strike in Strait of Hormuz, oil $94.71;
    new Israeli gates could cut off 70,000 Palestinians in West Bank.
  AFRICA: Cairo tanker fire kills 31; S. Africa court throws out
    Phala Phala report; ~2,000 migrants reach Canary Islands in a day;
    DR Congo halts cobalt exports again as prices drop.
  SOUTH ASIA: first Pakistani astronaut boards Tiangong; Bangladesh
    press report (84 arrests, 19 deaths); Hasina vows return;
    Pakistan, Saudi Arabia, Turkiye plan joint defence pact.
  EAST ASIA & PACIFIC: Bank of Korea hikes to 3.25%; Nikkei +1.6%,
    Kospi +1.9%; N. Korea expels Swiss envoy; Beijing pushes back
    on US tariff plans.
  MARKETS & ECONOMY: AI sell-off, Nasdaq near bear, Nvidia -3.9%;
    durable goods +0.2% to $346.7B; Fed hike bets at 93.5%;
    world trade flows surge as AI goods overwhelm barriers.
  SPORT, SPACE & CULTURE: UCL - Lille stun Bayern 2-1, Liverpool 3-0;
    FCC clears SpaceX 1M satellites; Miss Universe 2026 Jennifer
    Barreto; PSG draw 2-2 with Roma, Real Madrid last perfect record.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (246, 241, 231)
NAVY = (20, 33, 61)
GOLD = (201, 162, 39)
CREAM = (246, 241, 231)
INK = (26, 26, 26)
MUTED = (107, 99, 85)
PANEL_BG = (255, 255, 255)
PANEL_BORDER = (216, 207, 184)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


# (region title, colour, key-number label, key-number value, [4 stories])
PANELS = [
    ("NORTH AMERICA", (29, 53, 87), "GDP, Q3", "+4.3%",
     ["US proposes new tariffs on 14 partners, incl. China, EU, Japan and India",
      "US economy grew 4.3% in Q3, revised up from 3.4% - fastest in 3 years",
      "Jobless claims fell 13,000 to 189,000 in the week to 21 Nov",
      "Judge says FCC must stop ABC license review"]),
    ("LATIN AMERICA", (42, 157, 143), "SELIC RATE", "13.75%",
     ["Brazil curbs card debt; mid-month inflation seen at 0.34%",
      "Colombia's peso slides; dollar rate hits 3,592.03",
      "Venezuela signs 2 power deals with Siemens Energy",
      "Colombia special forces free hostages from Cartagena supermarket"]),
    ("EUROPE", (106, 76, 147), "ANTITRUST FINES", "$630M",
     ["UniCredit clears final hurdle in Commerzbank takeover",
      "Poland plans no-fly zone on eastern border; NATO sends AWACS",
      "Fragrance giants hit with $630M EU and UK antitrust fines",
      "European launcher delivers 36 satellites for Starlink rival"]),
    ("MIDDLE EAST", (155, 34, 38), "OIL PRICE", "$94.71",
     ["Houthis hit Saudi ports and Ras Tanura refinery; Riyadh intercepts missiles",
      "US tells citizens to leave Iran as war fears grow",
      "Ship hits mine in Strait of Hormuz and catches fire; oil at $94.71",
      "New Israeli gates could cut off 70,000 Palestinians in West Bank"]),
    ("AFRICA", (188, 108, 37), "DEAD IN CAIRO", "31",
     ["Cairo ring-road tanker fire kills at least 31, injures 21",
      "S. Africa court throws out Phala Phala report; Ramaphosa inquiry in doubt",
      "Canary Islands record ~2,000 migrant arrivals in a single day",
      "DR Congo halts cobalt exports again as prices drop"]),
    ("SOUTH ASIA", (224, 122, 95), "FIRST ABOARD TIANGONG", "1 astronaut",
     ["Pakistan's Zeeshan Ali boards China's Tiangong - 1st foreign astronaut there",
      "Report: 84 journalists arrested, 19 killed in Bangladesh since Hasina fell",
      "Hasina vows to return despite death sentence",
      "Pakistan, Saudi Arabia, Turkiye plan joint defence pact"]),
    ("EAST ASIA & PACIFIC", (69, 123, 157), "NIKKEI", "+1.6%",
     ["Bank of Korea resumes rate hikes to 3.25% as AI boom fuels growth",
      "Asian stocks rise, shrugging off US tariffs: Nikkei +1.6%, Kospi +1.9%",
      "N. Korea expels Swiss envoy over sanctions; 48 hours to leave",
      "Beijing pushes back against US plans for new tariffs"]),
    ("MARKETS & ECONOMY", (96, 108, 56), "NVIDIA", "-3.9%",
     ["AI sell-off deepens; Nasdaq nears bear market as Nvidia falls 3.9%",
      "US durable goods orders rose 0.2% in October to $346.7B",
      "Traders price 93.5% chance of a Fed rate rise in December",
      "World trade flows surge as AI goods overwhelm barriers"]),
    ("SPORT, SPACE & CULTURE", (196, 69, 105), "SATELLITES", "1M",
     ["Champions League: Lille stun Bayern 2-1; Liverpool win 3-0 at Brugge",
      "FCC clears SpaceX to launch 1M satellites for orbital data centres",
      "Jennifer Barreto wins Miss Universe 2026",
      "PSG draw 2-2 with Roma; Real Madrid last perfect UCL record"]),
]


def wrap(draw, text, fnt, max_w, max_lines=2):
    """Greedy word wrap to at most max_lines lines, truncating with ..."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
            if len(lines) == max_lines:
                break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    if len(lines) == max_lines and (
            draw.textlength(" ".join(lines), font=fnt) < draw.textlength(text, font=fnt)):
        # text did not fit: ellipsize the last line
        last = lines[-1]
        while last and draw.textlength(last + "...", font=fnt) > max_w:
            last = last.rsplit(" ", 1)[0] if " " in last else last[:-1]
        lines[-1] = last + "..."
    return lines


def tint(rgb, frac):
    """Blend a colour toward white by frac (0..1)."""
    return tuple(int(c + (255 - c) * frac) for c in rgb)


def draw_panel(draw, idx, x, y, w, h, title, colour, key_label, key_value, stories):
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=PANEL_BG, outline=PANEL_BORDER, width=1)
    # Region header bar.
    bar_h = 32
    draw.rectangle([x, y, x + w - 1, y + bar_h - 1], fill=colour)
    f_title = font(SANS_B, 15)
    draw.text((x + 14, y + 8), title, font=f_title, fill=(255, 255, 255))
    f_num = font(SANS_B, 14)
    num = "%02d" % (idx + 1)
    nw = draw.textlength(num, font=f_num)
    draw.text((x + w - 12 - nw, y + 8), num, font=f_num, fill=(255, 255, 255))
    # Stories.
    f_story = font(SANS, 13)
    sx = x + 14
    sw = w - 28
    cy = y + bar_h + 12
    for story in stories:
        lines = wrap(draw, story, f_story, sw - 16, max_lines=2)
        draw.text((sx, cy), "\u25b8", font=f_story, fill=colour)
        ty = cy
        for line in lines:
            draw.text((sx + 16, ty), line, font=f_story, fill=INK)
            ty += 17
        cy = ty + 10
    # Key-number strip anchored at the panel bottom.
    strip_y = y + h - 46
    draw.rectangle([x + 1, strip_y, x + w - 2, y + h - 2], fill=tint(colour, 0.90))
    draw.rectangle([x + 1, strip_y, x + w - 2, strip_y], fill=colour)
    f_lab = font(SANS_B, 9)
    draw.text((x + 14, strip_y + 6), key_label, font=f_lab, fill=MUTED)
    f_val = font(SANS_B, 20)
    draw.text((x + 14, strip_y + 19), key_value, font=f_val, fill=colour)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Masthead.
    draw.rectangle([0, 0, W - 1, 107], fill=NAVY)
    draw.rectangle([0, 108, W - 1, 110], fill=GOLD)
    f_mast = font(SERIF_B, 40)
    draw.text((24, 22), "THE WORLD IN ONE DAY", font=f_mast, fill=CREAM)
    f_sub = font(SANS, 13)
    draw.text((24, 76), "36 STORIES  \u00b7  9 REGIONS  \u00b7  ONE DAY",
              font=f_sub, fill=(201, 162, 39))
    f_day = font(SANS_B, 16)
    day = "THURSDAY"
    dw = draw.textlength(day, font=f_day)
    draw.text((W - 24 - dw, 20), day, font=f_day, fill=CREAM)
    f_date = font(SANS_B, 26)
    date = "26 NOVEMBER 2026"
    dw = draw.textlength(date, font=f_date)
    draw.text((W - 24 - dw, 44), date, font=f_date, fill=CREAM)

    # 3x3 grid of region panels.
    pw, ph, gap = 325, 276, 8
    xs = [16, 349, 682]
    ys = [124, 408, 692]
    for i, panel in enumerate(PANELS):
        draw_panel(draw, i, xs[i % 3], ys[i // 3], pw, ph, *panel)

    # Footer: sources line.
    f_foot = font(SANS, 11)
    foot = ("Sources: Reuters \u00b7 BBC \u00b7 Dow Jones Newswires \u00b7 The Times "
            "\u00b7 Africanews \u00b7 Morningstar   —   All events of Thursday 26 November 2026")
    fw = draw.textlength(foot, font=f_foot)
    draw.text(((W - fw) / 2, 984), foot, font=f_foot, fill=MUTED)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()

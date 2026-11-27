#!/usr/bin/env python3
"""Build the entry image for make.fun news-image-20261127.

The artwork (assets/*.webp) was generated without any text; every word
on the page is typeset here with PIL so the headlines are perfectly
legible for the AI judge, which reads only the image. Layout: masthead
with the date large, the Kuwait drone strike as the lead story, four
world stories in a 2x2 grid, and the Thanksgiving storms closing the
page. Headline copy follows the reviewed spec (astra review,
2026-11-27): Brent's closing price leads the Hormuz cell with the mine
claim attributed to the IRGC, and every number is tied to the noun it
counts. Sub-headlines are wrapped with orphan control so no closing
line dangles as a single short word.

Run: python3 build_entry.py  ->  writes entry.png (1024x1024)
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
W = H = 1024
MARGIN = 32
CW = W - 2 * MARGIN  # content width

CREAM = (246, 241, 229)
NAVY = (27, 42, 74)
VERMILLION = (179, 57, 46)

SANS_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"

DRONE = "media-generation-spot-drone-0-753623f7-3859-4457-8275-003fbf5fff53.webp"
TANKER = "media-generation-spot-tanker-0-8d2ede82-0e6f-4055-a69b-4e6290f0c74b.webp"
EU = "media-generation-spot-eu-0-9383b44d-7d3c-4452-baa4-6a8c463b9798.webp"
EBOLA = "media-generation-spot-ebola-0-3120fa46-d97f-4746-a43c-772456f1dcf5.webp"
STORM = "media-generation-spot-storm-0-e0f40145-7f19-46b3-81f9-7ab5ab5556be.webp"
CONTAINERS = "media-generation-spot-containers-0-3c7c07f3-3cb0-4768-a664-cdc312ee2346.webp"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_cover(img, box_w, box_h):
    """Resize + center-crop img to exactly box_w x box_h."""
    scale = max(box_w / img.width, box_h / img.height)
    img = img.resize((round(img.width * scale), round(img.height * scale)),
                     Image.LANCZOS)
    x = (img.width - box_w) // 2
    y = (img.height - box_h) // 2
    return img.crop((x, y, x + box_w, y + box_h))


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width, with orphan control.

    If the final line ends up as a single word, borrow the last word
    of the previous line (when the combined line still fits) so the
    paragraph does not close on a dangling orphan word.
    """
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    if len(lines) >= 2:
        prev_words = lines[-2].split()
        if len(lines[-1].split()) == 1 and len(prev_words) >= 2:
            moved = prev_words[-1] + " " + lines[-1]
            if draw.textlength(moved, font=fnt) <= max_w:
                lines[-2] = " ".join(prev_words[:-1])
                lines[-1] = moved
    return lines


def fit_font(draw, text, path, start, max_w, floor=18):
    """Largest size <= start at which text fits max_w on one line."""
    size = start
    while size > floor and draw.textlength(text, font=font(path, size)) > max_w:
        size -= 1
    return font(path, size)


def centered(draw, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def rule(draw, y, thick=3):
    draw.rectangle([MARGIN, y, W - MARGIN, y + thick], fill=NAVY)
    return y + thick


def cell(draw, page, x, y, w, img_name, headline_lines, sub, accent_idx=None):
    """One grid story: thumbnail left, headline + sub right."""
    thumb = 158
    img = Image.open(os.path.join(ASSETS, img_name)).convert("RGB")
    page.paste(fit_cover(img, thumb, thumb), (x, y + 6))
    draw = ImageDraw.Draw(page)
    tx = x + thumb + 16
    tw = x + w - tx
    ty = y
    for i, line in enumerate(headline_lines):
        fnt = fit_font(draw, line, SANS_BOLD, 28, tw)
        fill = VERMILLION if i == accent_idx else NAVY
        draw.text((tx, ty), line, font=fnt, fill=fill)
        # Advance by the size actually used: when fit_font shrinks a long
        # headline, a fixed 34px step leaves a loose gap above the sub.
        ty += fnt.size + 6
    ty += 4
    fnt = font(SANS, 19)
    for line in wrap(draw, sub, fnt, tw):
        draw.text((tx, ty), line, font=fnt, fill=NAVY)
        ty += 24
    return draw


def main():
    page = Image.new("RGB", (W, H), CREAM)
    draw = ImageDraw.Draw(page)

    # --- masthead ---------------------------------------------------
    y = rule(draw, 26, 7)
    y = rule(draw, y + 5, 2)
    y = centered(draw, y + 12, "THE WORLD IN A DAY", font(SERIF_BOLD, 42), NAVY)
    y = centered(draw, y + 4, "FRIDAY, NOVEMBER 27, 2026",
                 font(SANS_BOLD, 46), VERMILLION)
    y = rule(draw, y + 12, 3)

    # --- lead story: Kuwait drone strike -----------------------------
    top = y + 16
    draw.text((MARGIN, top), "GULF", font=font(SANS_BOLD, 23),
              fill=VERMILLION)
    ly = top + 32
    for line in ["KUWAIT DRONE STRIKE KILLS", "TWO ITALIAN TECHNICIANS"]:
        fnt = fit_font(draw, line, SANS_BOLD, 47, 560)
        draw.text((MARGIN, ly), line, font=fnt, fill=NAVY)
        # Same fitted-size leading as the grid cells: a fixed 56px step
        # would leave a loose gap if fit_font shrinks the headline.
        ly += fnt.size + 9
    sub_fnt = font(SANS, 22)
    sub = ("The Nov. 26 strike hit an air-defense site. Kuwait and Italy "
           "cite an Iranian-made drone; Iran denies involvement.")
    for line in wrap(draw, sub, sub_fnt, 556):
        draw.text((MARGIN, ly + 6), line, font=sub_fnt, fill=NAVY)
        ly += 29
    drone = Image.open(os.path.join(ASSETS, DRONE)).convert("RGB")
    page.paste(fit_cover(drone, 372, 226), (W - MARGIN - 372, top + 4))
    draw = ImageDraw.Draw(page)
    y = rule(draw, top + 244, 3)

    # --- 2x2 grid ------------------------------------------------------
    gtop = y + 14
    colw = (CW - 24) // 2
    rowh = 196
    draw = cell(draw, page, MARGIN, gtop, colw, TANKER,
                ["BRENT CLOSES AT $96.57"],
                "IRGC says two tankers hit mines in the Strait of Hormuz.")
    draw = cell(draw, page, MARGIN + colw + 24, gtop, colw, EU,
                ["EU SUMMIT", "ENDS EARLY"],
                "No deal on a €45bn loan for Ukraine.")
    draw = cell(draw, page, MARGIN, gtop + rowh + 16, colw, CONTAINERS,
                ["CHINA, JAPAN AND EU", "CHALLENGE U.S. TARIFFS"],
                "They reject the overcapacity claim behind tariffs "
                "on 14 economies.")
    draw = cell(draw, page, MARGIN + colw + 24, gtop + rowh + 16, colw, EBOLA,
                ["DR CONGO EBOLA CASES", "TOP 12,000"],
                "5,904 deaths; fighting hampers relief.", accent_idx=1)
    y = rule(draw, gtop + 2 * rowh + 30, 3)

    # --- bottom strip: Thanksgiving storms ------------------------------
    top = y + 14
    strip_h = H - MARGIN - top
    storm = Image.open(os.path.join(ASSETS, STORM)).convert("RGB")
    page.paste(fit_cover(storm, 330, strip_h), (MARGIN, top))
    draw = ImageDraw.Draw(page)
    tx = MARGIN + 330 + 24
    tw = W - MARGIN - tx
    draw.text((tx, top + 2), "UNITED STATES", font=font(SANS_BOLD, 22),
              fill=VERMILLION)
    fnt = fit_font(draw, "THANKSGIVING STORMS HIT EASTERN U.S.",
                   SANS_BOLD, 33, tw)
    draw.text((tx, top + 32), "THANKSGIVING STORMS HIT EASTERN U.S.",
              font=fnt, fill=NAVY)
    sub_fnt = font(SANS, 21)
    sy = top + 32 + fnt.size + 10
    for line in wrap(draw, "More than 900,000 homes and businesses "
                           "lost power.", sub_fnt, tw):
        draw.text((tx, sy), line, font=sub_fnt, fill=NAVY)
        sy += 27

    out = os.path.join(HERE, "entry.png")
    page.save(out, optimize=True)
    # Self-check the deliverable: the judge reads only this file, so fail
    # loudly here rather than submitting a wrong-sized or corrupt image.
    import hashlib
    with Image.open(out) as check_img:
        assert check_img.size == (W, H), check_img.size
        check_img.verify()
    digest = hashlib.sha256(open(out, "rb").read()).hexdigest()
    print("wrote entry.png", os.path.getsize(out), "sha256", digest)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Draw 'The World' front page for Thursday, 26 November 2026.

Reads nothing from the network. Writes a deterministic 1024x1024 PNG.
All story text is written out below, from the day's reporting.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 250, 245)
INK = (17, 17, 17)
GREY = (90, 90, 90)
RULE = (17, 17, 17)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_MAST = font("DejaVuSerif-Bold.ttf", 56)
F_KICK = font("DejaVuSans-Bold.ttf", 12)
F_DATE = font("DejaVuSans.ttf", 12)
F_LEAD_H = font("DejaVuSerif-Bold.ttf", 28)
F_LEAD_D = font("DejaVuSans.ttf", 14)
F_SEC = font("DejaVuSans-Bold.ttf", 12)
F_HEAD = font("DejaVuSerif-Bold.ttf", 13)
F_DECK = font("DejaVuSans.ttf", 10)
F_FOOT = font("DejaVuSans.ttf", 10)

SECTIONS = [
    ("MIDDLE EAST", [
        ("Two Italians killed in Kuwait strike blamed on Iran",
         "Rheinmetall technicians died at a military site."),
        ("Houthis hit Saudi port; drones intercepted",
         "Projectile struck Jazan; drone stopped near Jeddah."),
        ("Trump: Iran war ends \u2018whenever I want it\u2019",
         "Tehran offered \u2018a chance to be smart\u2019, he says."),
        ("US probes suspected Iranian hacks of 50 tankers",
         "Ships carrying oil, gas and chemicals targeted."),
        ("Ten killed in Gaza in overnight strikes",
         "Hospital officials say ten Palestinians killed."),
        ("Iraqi forces enter militia stronghold",
         "Troops enter Jurf al-Sakhar, a militia bastion."),
        ("Iran denies Kuwait strike role",
         "Araghchi denies involvement; calls it suspicious."),
    ]),
    ("EUROPE", [
        ("EU budget summit ends early with no deal",
         "No 2028\u20132034 budget agreed; talks move to December."),
        ("Zelenskyy warns of a new mass Russian strike",
         "Missiles hit Kyiv; seven wounded, centre damaged."),
        ("Poland plans no-fly zone at Ukraine border",
         "Warsaw readies decree; presses NATO on missiles."),
        ("Merz defends Ukraine aid",
         "Russia poses an increasing threat, Merz says."),
        ("Cyberattack hits news agency AFP",
         "Client platform offline \u2018until further notice\u2019."),
        ("Italy rebukes Kyiv over ships hit off Libya",
         "Rome criticises attacks on Russian vessels."),
        ("Puigdemont to return to Spain on 12 December",
         "Separatist leader announces return after years away."),
        ("Spain votes Sunday; conservatives lead",
         "Snap election looms; opposition leads in polls."),
    ]),
    ("NORTH AMERICA", [
        ("Thanksgiving storm cuts power to 980,000",
         "Four states hit hardest as storms strike coasts."),
        ("FedEx jet overruns Miami runway",
         "Jet overshoots; all but one runway closed."),
        ("Huawei convicted of fraud and trade-secret theft",
         "Jury convicts on 10 of 12 counts in Brooklyn."),
        ("Senator blames Iran war, tariffs for food prices",
         "Holiday grocery bills show the cost, Van Hollen says."),
        ("Nvidia turmoil reaches Washington",
         "Congress briefed; Schumer alleges violations."),
        ("Hackers breach CIA intelligence system",
         "No classified data reported taken."),
        ("100th Macy\u2019s parade postponed by weather",
         "Parade moves to Saturday as storms bear down."),
    ]),
    ("ASIA & THE PACIFIC", [
        ("New Zealand result leaves Luxon one seat short",
         "Coalition holds 65 of 130 seats after recount."),
        ("Mumbai marks 18 years since 26/11 attacks",
         "France, Israel honour victims, two French killed."),
        ("Philippines ends ASEAN chair with no sea code",
         "No South China Sea code as rift over China surfaces."),
        ("Delhi presses US to settle tariff fight",
         "Duties cost exporters orders, buyers pay more."),
        ("China launches Shenzhou-24, Pakistani astronaut",
         "Historic crew member flies to Tiangong station."),
        ("China condemns US over Huawei verdict",
         "Beijing criticises trade-secret, sanctions case."),
        ("Australian envoy meets Tamil Nadu leader",
         "Philip Green meets Chief Minister Vijay."),
    ]),
    ("AFRICA", [
        ("Guinea-Bissau junta delays elections to 2028",
         "Vote moved from December 2026; rule extended."),
        ("Cairo tanker fire kills 31",
         "Blaze in Giza\u2019s Warraq district after ring-road crash."),
        ("Driver, 21, held over Cairo tanker crash",
         "Driver detained as investigators examine wreck."),
        ("Health minister visits Giza fire injured",
         "Minister tours hospitals; toll reaches 31."),
        ("Congo Ebola cases pass 12,000",
         "5,900 deaths; second-largest outbreak on record."),
        ("A year after the coup that stopped a vote",
         "Junta seized power on 26 November 2025."),
    ]),
    ("LATIN AMERICA", [
        ("Argentina bars central bank from printing money",
         "Deputies approve Milei-backed law 141\u20130."),
        ("US unveils surprise tariffs on Brazil goods",
         "10% duty on aircraft among new levies."),
        ("Deported Salvadoran heads for Spain",
         "Mistakenly deported, he hopes to return."),
        ("Cocaine route runs through Guinea-Bissau",
         "Trafficking fuels the country\u2019s crises, experts say."),
    ]),
    ("MARKETS & SCIENCE", [
        ("Dow tops 50,000 for the first time",
         "Milestone hit as Nvidia-linked tech retreats."),
        ("Shanghai rallies 3.7% as markets rise",
         "Stocks in Asia, Europe and the US climb."),
        ("Wall Street swings on AI profits, tariffs",
         "Worries over AI earnings and trade duties."),
        ("NASA images show gash in asteroid it struck",
         "Stadium-sized scar revealed from DART mission."),
        ("Kyiv claims 1.6 million Russian troops lost",
         "Losses since February 2022 put above 1.6 million."),
        ("Russia repatriates citizens from China",
         "Citizens accused of raising $2.3bn illegally."),
        ("EU deadlock delays Ukraine loan",
         "Budget failure also stalls a loan for Kyiv."),
    ]),
]

LEAD_HEAD = "Drone strike in Kuwait kills two Italians; Iran blamed, Tehran denies"
LEAD_DECK = ("Two technicians working on a Rheinmetall air-defence system died at a Kuwaiti "
             "military site on Thursday. Italy and Kuwait blamed Iran. Iran\u2019s foreign "
             "minister denied any role and called the incident suspicious.")


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 26  # margin

    # --- masthead ---
    y = 16
    dateline = "THURSDAY, NOVEMBER 26, 2026  \u2022  ONE DAY\u2019S WORLD NEWS IN ONE PAGE"
    tw = d.textlength(dateline, font=F_DATE)
    d.text(((W - tw) / 2, y), dateline, font=F_DATE, fill=GREY)
    y += 20
    title = "The World"
    tw = d.textlength(title, font=F_MAST)
    d.text(((W - tw) / 2, y - 6), title, font=F_MAST, fill=INK)
    y += 60
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=3)
    d.line([(mx, y + 5), (W - mx, y + 5)], fill=RULE, width=1)
    y += 13

    # --- lead story ---
    d.text((mx, y), "THE LEAD \u2014 KUWAIT", font=F_KICK, fill=INK)
    y += 18
    for line in wrap(d, LEAD_HEAD, F_LEAD_H, W - 2 * mx):
        d.text((mx, y), line, font=F_LEAD_H, fill=INK)
        y += 32
    y += 2
    for line in wrap(d, LEAD_DECK, F_LEAD_D, W - 2 * mx):
        d.text((mx, y), line, font=F_LEAD_D, fill=INK)
        y += 18
    y += 7
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=2)
    y += 9
    top = y

    # --- three columns, flowing sections ---
    gutter = 18
    col_w = (W - 2 * mx - 2 * gutter) // 3
    cols_x = [mx, mx + col_w + gutter, mx + 2 * (col_w + gutter)]
    bottom = H - 30
    col = 0
    cy = top
    for sec_name, stories in SECTIONS:
        first_h = len(wrap(d, stories[0][0], F_HEAD, col_w))
        need = 18 + first_h * 15 + 13 + 6
        if cy + need > bottom and col < 2:
            col += 1
            cy = top
        d.text((cols_x[col], cy), sec_name, font=F_SEC, fill=INK)
        cy += 15
        d.line([(cols_x[col], cy), (cols_x[col] + col_w, cy)], fill=RULE, width=1)
        cy += 5
        for head, deck in stories:
            hlines = wrap(d, head, F_HEAD, col_w)
            dlines = wrap(d, deck, F_DECK, col_w)
            need = len(hlines) * 15 + len(dlines) * 13 + 6
            if cy + need > bottom:
                if col >= 2:
                    raise RuntimeError("OVERFLOW: story does not fit: " + head)
                col += 1
                cy = top
                d.text((cols_x[col], cy), sec_name + " (cont.)", font=F_SEC, fill=INK)
                cy += 15
                d.line([(cols_x[col], cy), (cols_x[col] + col_w, cy)], fill=RULE, width=1)
                cy += 5
            for line in hlines:
                d.text((cols_x[col], cy), line, font=F_HEAD, fill=INK)
                cy += 15
            for line in dlines:
                d.text((cols_x[col], cy), line, font=F_DECK, fill=GREY)
                cy += 13
            cy += 6
        cy += 5

    # --- footer ---
    d.line([(mx, H - 26), (W - mx, H - 26)], fill=RULE, width=1)
    foot = "The World  \u2022  Thursday, November 26, 2026  \u2022  46 stories, 7 sections"
    tw = d.textlength(foot, font=F_FOOT)
    d.text(((W - tw) / 2, H - 20), foot, font=F_FOOT, fill=GREY)
    return img


def main():
    img = draw_page()
    img.save("/tmp/entry-draft.png", optimize=True)


if __name__ == "__main__":
    main()

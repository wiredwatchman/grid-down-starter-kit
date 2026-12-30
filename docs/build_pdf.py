import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, KeepTogether, PageBreak)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

out = sys.argv[1]
F = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DV", F + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", F + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DVI", "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("DV", normal="DV", bold="DVB", italic="DVI", boldItalic="DVB")

NAVY = colors.HexColor("#15232d")
GOLD = colors.HexColor("#e8b84c")
TEAL = colors.HexColor("#2f8f96")
LIGHT = colors.HexColor("#eef6f7")
CREAM = colors.HexColor("#fdf6e6")

UTM = "utm_source=claude_duet&utm_campaign=free_guide_grid_down_starter&utm_medium=pdf"
SITE = "https://thewiredwatchman.com/?" + UTM
SUB = "https://www.youtube.com/@TheWiredWatchman?sub_confirmation=1&" + UTM
VID_OLD = "https://www.youtube.com/watch?v=hiqTf9G573w&" + UTM
VID_NEW = "https://www.youtube.com/watch?v=pGWod21MXn8&" + UTM
REPO = "https://github.com/wiredwatchman/AI-Survival-USB"
READY = "https://www.ready.gov/sites/default/files/2024-08/ready.gov_power-outage_info-sheet.pdf"
CDC = "https://www.cdc.gov/water-emergency/about/"

body = ParagraphStyle("b", fontName="DV", fontSize=9.4, leading=12.6, textColor=NAVY)
small = ParagraphStyle("s", parent=body, fontSize=8, leading=10.4)
h2 = ParagraphStyle("h2", fontName="DVB", fontSize=12.5, leading=15, textColor=TEAL,
                    spaceBefore=7, spaceAfter=3)
cell = ParagraphStyle("c", parent=body, fontSize=8.8, leading=11.4)
cellb = ParagraphStyle("cb", parent=cell, fontName="DVB")
quote = ParagraphStyle("q", parent=body, fontName="DVI", fontSize=9.6, leading=13)


def L(url, text):
    return f'<link href="{url}" color="#2f8f96"><u>{text}</u></link>'


def header(c, doc):
    c.saveState()
    w, h = letter
    if doc.page == 1:
        c.setFillColor(NAVY)
        c.rect(0, h - 1.32 * inch, w, 1.32 * inch, fill=1, stroke=0)
        c.setFillColor(GOLD)
        c.setFont("DVB", 24)
        c.drawString(0.6 * inch, h - 0.66 * inch, "THE GRID DOWN STARTER KIT")
        c.setFillColor(colors.white)
        c.setFont("DV", 11)
        c.drawString(0.6 * inch, h - 0.95 * inch,
                     "Offline AI, Wikipedia and maps on one USB stick, before the lights go out.")
        c.setFont("DVI", 9)
        c.drawString(0.6 * inch, h - 1.16 * inch,
                     "A free printable from Joseph, The Wired Watchman  \u2022  thewiredwatchman.com")
    else:
        c.setFillColor(NAVY)
        c.rect(0, h - 0.5 * inch, w, 0.5 * inch, fill=1, stroke=0)
        c.setFillColor(GOLD)
        c.setFont("DVB", 11)
        c.drawString(0.6 * inch, h - 0.32 * inch, "THE GRID DOWN STARTER KIT")
        c.setFillColor(colors.white)
        c.setFont("DV", 9)
        c.drawRightString(w - 0.6 * inch, h - 0.32 * inch, "page 2 of 2")
    c.setFillColor(colors.HexColor("#5b6b75"))
    c.setFont("DV", 7.2)
    c.drawString(0.6 * inch, 0.42 * inch,
                 "Free to print and share with your family. General information only; not medical, "
                 "electrical or legal advice. In an emergency, call 911.")
    c.drawString(0.6 * inch, 0.28 * inch, "Version 1, Dec 29, 2026  \u2022  The Wired Watchman")
    c.restoreState()


def box(flow, bg, border):
    t = Table([[flow]], colWidths=[7.3 * inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BOX", (0, 0), (-1, -1), 1.2, border),
        ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return t


def grid(rows, widths, head=True):
    data = [[Paragraph(x, cellb if (head and i == 0) else cell) for x in r]
            for i, r in enumerate(rows)]
    t = Table(data, colWidths=widths)
    st = [
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#b7cfd2")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]
    if head:
        st.append(("BACKGROUND", (0, 0), (-1, 0), LIGHT))
    t.setStyle(TableStyle(st))
    return t


s = []
# ---------- PAGE 1 ----------
s.append(Paragraph(
    "When the power's out and the internet's gone, your phone turns into a very expensive "
    "flashlight. I've spent nearly 30 years fixing machines at 2 A.M., and the first rule I "
    "learned is simple: have the manual <i>before</i> you need it. This kit is how I keep useful "
    "knowledge on a stick that lives in an ammo can. No account, no subscription, and after setup, "
    "no internet.", body))
s.append(Paragraph("What goes on the stick", h2))
s.append(grid([
    ["Layer", "What it does", "Status"],
    ["<b>1. The AI</b>",
     "A chat assistant that runs on your own computer. My free AI Survival USB guide walks you "
     "through it: the free Ollama program plus an open AI model, copied to the drive. Repo: "
     + L(REPO, "github.com/wiredwatchman/AI-Survival-USB"),
     "<b>Works today.</b> Free guide on GitHub since October."],
    ["<b>2. The library</b>",
     "Kiwix, a free reader that opens Wikipedia with no internet. In 2022, Kiwix listed English "
     "Wikipedia at about 91 GB with pictures, 46 GB without, and 12 GB for the \"mini\" summaries. "
     "Files grow, so check the size before you buy a drive.",
     "Free and ready to download."],
    ["<b>3. The maps</b>",
     "An offline map app on your phone (Organic Maps is free) with your county and the routes to "
     "family already downloaded. Print a paper road map too. Batteries die; paper just gets wrinkly.",
     "Free. Download at home, on Wi-Fi."],
    ["<b>4. The paper pack</b>",
     "Printed official guides for power outages and safe water, plus your family's phone numbers. "
     "See page 2.",
     "Print it tonight."],
], [1.15 * inch, 4.45 * inch, 1.7 * inch]))

s.append(Paragraph("What you need", h2))
s.append(grid([
    ["Item", "For the AI only", "AI + full Wikipedia"],
    ["Computer", "Windows PC, 8 GB RAM minimum, 16 GB better (Mac and Linux notes are in the repo)",
     "Same"],
    ["USB drive", "16 GB or larger (32 GB suggested), USB 3.0 if you can", "128 GB or larger"],
    ["Internet", "Only for setup, about 5 GB of downloads", "Plus the Wikipedia file"],
    ["Time", "About an hour, mostly waiting on downloads", "Longer; let it run overnight"],
    ["Storage", "A metal ammo can with a tight lid", "Same"],
], [1.15 * inch, 3.65 * inch, 2.5 * inch]))

s.append(Paragraph("Build checklist", h2))
steps = [
    "Watch the original build video: " + L(VID_OLD, "Free Survival USB: Build Your Own Offline AI"),
    "Follow the README in the GitHub repo, one step at a time. Don't skip the test.",
    "<b>Turn Wi-Fi off and test it.</b> If it only works online, it isn't a survival USB yet.",
    "Add Kiwix and the Wikipedia file that fits your drive.",
    "Download offline maps for your area on every family phone.",
    "Print the paper pack on page 2 and put it in the can with the stick.",
    "Label the drive and write the start steps on a card. Future you, at night, with a "
    "flashlight in your teeth, will say thank you.",
    "Test it every few months. I do mine when I change the smoke detector batteries.",
]
s.append(grid([["\u2610", x] for x in steps], [0.3 * inch, 7.0 * inch], head=False))

s.append(PageBreak())
# ---------- PAGE 2 ----------
s.append(Spacer(1, 0.05 * inch))
s.append(box(Paragraph(
    "<font name='DVB' color='#15232d' size='12.5'>The one rule: look it up, then check it twice.</font><br/>"
    "An AI answers from memory, and it can sound dead sure and still be wrong. On a normal day "
    "that's annoying. When the question is a medicine dose, how to treat your water, or whether "
    "that plant is safe to eat, wrong can hurt somebody. So for anything about health, water or "
    "electricity, use the printed official guide and check more than one source. The AI is a "
    "helper for finding things, not the final word. In a real emergency, call 911 if you can.",
    body), CREAM, GOLD))

s.append(Paragraph("The paper pack (print these, they're free)", h2))
s.append(grid([
    ["Print this", "Why"],
    ["Ready.gov power outage info sheet: " + L(READY, "ready.gov power outage sheet (PDF)"),
     "What to do before, during and after an outage, including food and generator safety."],
    ["CDC, How to Make Water Safe in an Emergency: " + L(CDC, "cdc.gov/water-emergency"),
     "Boiling, disinfecting and storing water, straight from the source. Print it; don't ask the AI."],
    ["Your own family card",
     "Phone numbers, meeting place, and a list of each person's medicines and allergies. "
     "Your phone's contact list won't help when the phone's dead."],
    ["Survival field manuals",
     "U.S. Army survival manuals are government works and free to print. Hesperian Health Guides "
     "offers free health books to download; follow their sharing terms."],
], [3.1 * inch, 4.2 * inch]))

s.append(Paragraph("Coming next: the Grid Down AI upgrade", h2))
s.append(Paragraph(
    "<b>This part is a build plan, not a finished product.</b> I'm building it now, and when it runs "
    "with the internet unplugged, I'll film it and post the guide free, same as the first one. "
    "Here's the plan:", body))
s.append(Spacer(1, 3))
s.append(grid([
    ["Part", "The plan"],
    ["The brain", "A smaller, newer open model (Qwen 3.5, the 2B or 4B size) so it fits on more machines."],
    ["The engine", "The free llama.cpp program run from the stick, with a chat page in your browser and nothing installed."],
    ["The library", "Kiwix plus my own survival library: water, medical, food, shelter, power and radio."],
    ["The rule", "The AI looks up the page in the library first, quotes it, and tells you which guide it came from."],
    ["The power", "A Raspberry Pi 5 with a small solar panel and battery. Kiwix can turn a Pi into its own "
                  "offline Wi-Fi network so family phones can connect."],
], [1.15 * inch, 6.15 * inch]))
s.append(Paragraph("Straight answers", h2))
s.append(grid([
    ["Is an ammo can an EMP shield?",
     "No. It's a good, dry, sturdy box with some shielding. I won't tell you it's more than that."],
    ["Does it need the internet?", "Only to set it up. After that, test it with Wi-Fi off."],
    ["Will it run on any computer?",
     "No. Today's build wants at least 8 GB of RAM, and the main guide is for Windows. Test yours before you need it."],
    ["Can it charge my phone?", "No. I asked."],
], [2.2 * inch, 5.1 * inch], head=False))
s.append(Spacer(1, 7))
s.append(box(Paragraph(
    "<font name='DVB' size='10.5'>Keep learning with me.</font>  Watch the new video: "
    + L(VID_NEW, "the Grid Down AI build plan") + ".  "
    + L(SUB, "Subscribe on YouTube") + " for the unplugged test, and find more free tools and "
    "factory-floor stories at " + L(SITE, "thewiredwatchman.com") + ".<br/>"
    "<font name='DVI'>I'm Joseph, The Wired Watchman. Stay curious, and stay ready.</font>",
    body), LIGHT, TEAL))

doc = BaseDocTemplate(out, pagesize=letter, title="The Grid Down Starter Kit",
                      author="Joseph, The Wired Watchman",
                      subject="Free printable: offline AI, Wikipedia and maps on a USB stick")
w, h = letter
f1 = Frame(0.6 * inch, 0.6 * inch, w - 1.2 * inch, h - 1.32 * inch - 0.75 * inch, id="f1",
           leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
f2 = Frame(0.6 * inch, 0.6 * inch, w - 1.2 * inch, h - 0.5 * inch - 0.75 * inch, id="f2",
           leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates([PageTemplate(id="p1", frames=[f1], onPage=header, autoNextPageTemplate="p2"),
                      PageTemplate(id="p2", frames=[f2], onPage=header)])
doc.build(s)
print("ok")

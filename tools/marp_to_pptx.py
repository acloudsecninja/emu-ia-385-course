"""Convert IA 385 Marp markdown decks to editable .pptx files.

Each Slides/weekXX/*.md becomes Slides/weekXX/weekXX-slides.pptx.
Run: python tools/marp_to_pptx.py
"""
import glob, os, re
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

SLIDES_DIR = os.path.join(os.path.dirname(__file__), "..", "Slides")
DARK = RGBColor(0x1B, 0x1B, 0x1B)
ACCENT = RGBColor(0x0B, 0x5A, 0x8D)
CODE_BG = RGBColor(0xF2, 0xF2, 0xF2)


def split_slides(text):
    # drop marp front matter
    parts = re.split(r"^---\s*$", text, flags=re.M)
    return [p.strip() for p in parts if p.strip() and "marp: true" not in p]


def clean_inline(s):
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"\*(.+?)\*", r"\1", s)
    return s.replace("`", "").replace("\\", "")


def add_slide(prs, md):
    blank = prs.slide_layouts[6]
    slide = prs.slides.add_slide(blank)
    lines = [l.rstrip() for l in md.splitlines()]
    title, body, code = None, [], []
    in_code = False
    for l in lines:
        if l.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            code.append(l)
            continue
        if re.match(r"^#{1,3}\s", l):
            if title is None:
                title = clean_inline(re.sub(r"^#{1,3}\s*", "", l))
            else:
                body.append(("h", clean_inline(re.sub(r"^#{1,3}\s*", "", l))))
        elif re.match(r"^[-*]\s", l):
            body.append(("b", clean_inline(re.sub(r"^[-*]\s+", "", l))))
        elif re.match(r"^\d+\.\s", l):
            body.append(("b", clean_inline(l)))
        elif l.strip():
            body.append(("t", clean_inline(l)))

    top = Inches(0.35)
    if title:
        tb = slide.shapes.add_textbox(Inches(0.4), top, Inches(9.2), Inches(0.9))
        p = tb.text_frame.paragraphs[0]
        r = p.add_run(); r.text = title
        r.font.size = Pt(30); r.font.bold = True; r.font.color.rgb = ACCENT
        top = Inches(1.2)

    if body:
        tb = slide.shapes.add_textbox(Inches(0.4), top, Inches(9.2), Inches(6.5) - (top - Inches(0.35)))
        tf = tb.text_frame; tf.word_wrap = True
        first = True
        for kind, txt in body:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            r = p.add_run()
            if kind == "h":
                r.text = txt; r.font.size = Pt(18); r.font.bold = True
                r.font.color.rgb = DARK; p.space_before = Pt(10)
            elif kind == "b":
                r.text = "• " + txt.lstrip("• ").strip()
                r.font.size = Pt(16); r.font.color.rgb = DARK; p.space_before = Pt(4)
            else:
                r.text = txt; r.font.size = Pt(14); r.font.color.rgb = DARK
        top = Inches(6.0) if code else top

    if code:
        h = min(Inches(0.3 * len(code)), Inches(2.2))
        box = slide.shapes.add_textbox(Inches(0.4), Inches(7.5) - h - Inches(0.3), Inches(9.2), h)
        box.fill.solid(); box.fill.fore_color.rgb = CODE_BG
        tf = box.text_frame; tf.word_wrap = True
        for i, cl in enumerate(code[:14]):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            r = p.add_run(); r.text = cl or " "
            r.font.size = Pt(12); r.font.name = "Consolas"; r.font.color.rgb = DARK


def convert(md_path):
    prs = Presentation()
    prs.slide_width = Inches(10); prs.slide_height = Inches(7.5)
    text = open(md_path, encoding="utf-8").read()
    for chunk in split_slides(text):
        add_slide(prs, chunk)
    out = md_path.replace("-slides.md", "-slides.pptx")
    prs.save(out)
    return out, len(prs.slides._sldIdLst)


def main():
    for path in sorted(glob.glob(os.path.join(SLIDES_DIR, "week*", "*.md"))):
        out, n = convert(path)
        print(f"{os.path.basename(out)}: {n} slides")


if __name__ == "__main__":
    main()

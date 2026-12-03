"""Build Word and PowerPoint deliverables from the canonical report and results."""
from pathlib import Path
import json
import re

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches as PptInches, Pt as PptPt
import markdown

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "reports" / "report.md"
RESULTS = json.loads((ROOT / "docs" / "results.json").read_text(encoding="utf-8"))
FIGURES = ROOT / "reports" / "figures"


def clean_markdown(text):
    """إزالة علامات Markdown البسيطة مع إبقاء نص التقرير كما هو."""
    return re.sub(r"\*\*|`", "", text).strip()


def export_html():
    """إنشاء نسخة HTML عربية مناسبة للعرض والطباعة من التقرير."""
    body = markdown.markdown(REPORT.read_text(encoding="utf-8"), extensions=["tables", "fenced_code"])
    style = (
        "body{font-family:Arial,Tahoma,sans-serif;line-height:1.75;max-width:900px;"
        "margin:32px auto;padding:0 30px;color:#222}h1,h2,h3{color:#214e59}"
        "h1{border-bottom:2px solid #2a9d8f;padding-bottom:12px}"
        "table{border-collapse:collapse;width:100%;font-size:14px}"
        "td,th{border:1px solid #bbb;padding:8px;vertical-align:top}"
        "th{background:#e8f2f0}img{display:block;max-width:95%;max-height:450px;"
        "margin:14px auto;object-fit:contain}a{color:#167d7f}"
        "code{direction:ltr;unicode-bidi:embed}li{margin:4px 0}"
        "@page{size:A4;margin:16mm}"
    )
    html = f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{style}</style></head><body>{body}</body></html>'
    (ROOT / "reports" / "report.html").write_text(html, encoding="utf-8")


def export_docx():
    """تحويل التقرير الأساسي ورسومه إلى ملف Word."""
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(0.65)
    section.bottom_margin = Inches(0.65)
    normal = doc.styles["Normal"]
    normal.font.name = "Arial"
    normal.font.size = Pt(10)
    lines = REPORT.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line or line == "---":
            i += 1
            continue
        if line.startswith("!["):
            match = re.search(r"\(([^)]+)\)", line)
            if match:
                image = doc.add_paragraph()
                image.alignment = WD_ALIGN_PARAGRAPH.CENTER
                image.add_run().add_picture(str(REPORT.parent / match.group(1)), width=Inches(6.0))
            i += 1
            continue
        if line.startswith("|"):
            table_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [clean_markdown(x) for x in lines[i].strip().strip("|").split("|")]
                if not all(set(x) <= set("-:") for x in cells):
                    table_lines.append(cells)
                i += 1
            if table_lines:
                table = doc.add_table(rows=1, cols=len(table_lines[0]))
                table.style = "Light Shading Accent 1"
                for row_idx, row in enumerate(table_lines):
                    cells = table.rows[0].cells if row_idx == 0 else table.add_row().cells
                    for col_idx, value in enumerate(row):
                        cells[col_idx].text = value
                doc.add_paragraph()
            continue
        if line.startswith("# "):
            doc.add_heading(clean_markdown(line[2:]), 0)
        elif line.startswith("## "):
            doc.add_heading(clean_markdown(line[3:]), 1)
        elif line.startswith("### "):
            doc.add_heading(clean_markdown(line[4:]), 2)
        elif line.startswith("- "):
            doc.add_paragraph(clean_markdown(line[2:]), style="List Bullet")
        elif re.match(r"\d+\. ", line):
            doc.add_paragraph(clean_markdown(re.sub(r"^\d+\. ", "", line)), style="List Number")
        else:
            paragraph = doc.add_paragraph(clean_markdown(line))
            paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        i += 1
    doc.save(ROOT / "reports" / "report.docx")


def add_text(slide, x, y, w, h, text, size=20, bold=False, color=(35, 48, 62)):
    box = slide.shapes.add_textbox(PptInches(x), PptInches(y), PptInches(w), PptInches(h))
    frame = box.text_frame
    frame.word_wrap = True
    for idx, line in enumerate(text.split("\n")):
        paragraph = frame.paragraphs[0] if idx == 0 else frame.add_paragraph()
        paragraph.text = line
        paragraph.font.size = PptPt(size)
        paragraph.font.bold = bold
        paragraph.font.color.rgb = RGBColor(*color)
    return box


def add_slide_title(slide, title, subtitle=None):
    add_text(slide, 0.65, 0.35, 12, 0.55, title, 28, True)
    if subtitle:
        add_text(slide, 0.7, 0.95, 12, 0.5, subtitle, 14, False, (90, 104, 115))


def export_pptx():
    """إنشاء عرض موجز بأرقام مأخوذة مباشرة من results.json."""
    r = RESULTS
    prs = Presentation()
    prs.slide_width = PptInches(13.333)
    prs.slide_height = PptInches(7.5)
    blank = prs.slide_layouts[6]

    slide = prs.slides.add_slide(blank)
    add_text(slide, 0.85, 1.6, 11.6, 0.85, "Sufra Express | Demand analysis", 34, True)
    add_text(slide, 0.9, 2.65, 11, 1.25,
             f"Adjusted promotion associations: email {r['email_adj']:+.0%} | homepage {r['home_adj']:+.0%}\n"
             f"{r['n_priority']} high-volume, high-volatility meals | CV {r['priority_cv_min']:.2f}–{r['priority_cv_max']:.2f}",
             23, False, (35, 112, 124))
    add_text(slide, 0.9, 6.5, 11, 0.4, "Associations are observational and do not establish causality.", 13, False, (90, 104, 115))

    slide = prs.slides.add_slide(blank)
    add_slide_title(slide, "Demand changed over the observed weeks", "Weekly orders and category concentration")
    slide.shapes.add_picture(str(FIGURES / "fig1_weekly_demand.png"), PptInches(0.5), PptInches(1.55), width=PptInches(6.1))
    slide.shapes.add_picture(str(FIGURES / "fig2_categories.png"), PptInches(6.8), PptInches(1.55), width=PptInches(6.0))
    add_text(slide, 0.8, 6.5, 11.6, 0.45,
             f"Weekly average {r['avg_weekly']:,.0f}; first-to-last 10-week change {r['trend_pct']:+.0%}; {r['n_cat80']} of {r['n_cat']} categories reach 80%.", 16)

    slide = prs.slides.add_slide(blank)
    add_slide_title(slide, "Promotion presence is associated with higher orders", "Matched meal-center comparisons and adjusted estimates")
    slide.shapes.add_picture(str(FIGURES / "fig4_promo_boxplot.png"), PptInches(0.5), PptInches(1.45), width=PptInches(7.1))
    add_text(slide, 8.0, 1.9, 4.7, 2.8,
             f"Adjusted association\nEmail: {r['email_adj']:+.0%}\nHomepage: {r['home_adj']:+.0%}\n\nDiscount +10 percentage points: {r['disc_10pp']:+.0%}",
             22, False, (35, 112, 124))
    add_text(slide, 0.8, 6.45, 11.6, 0.55,
             f"Email pairs: {r['emailer']['pairs']:,}; homepage pairs: {r['homepage']['pairs']:,}; promo overlap: {r['both_share_of_email']:.0%}.", 15)

    slide = prs.slides.add_slide(blank)
    add_slide_title(slide, "Meals combine high volume and volatility", "Stock priorities are relative to the eligible meal medians")
    slide.shapes.add_picture(str(FIGURES / "fig6_volatility.png"), PptInches(0.55), PptInches(1.4), width=PptInches(7.0))
    lead = ", ".join(str(x["meal_id"]) for x in r["top_cv"][:3])
    add_text(slide, 7.9, 2.0, 4.7, 2.5,
             f"Priority meals: {r['n_priority']} of {r['n_eligible']}\nCV range: {r['priority_cv_min']:.2f}–{r['priority_cv_max']:.2f}\nHighest CV meals: {lead}",
             21, False, (35, 112, 124))

    slide = prs.slides.add_slide(blank)
    add_slide_title(slide, "Pilot changes and measure their outcomes", "Recommendations and limits")
    add_text(slide, 0.8, 1.5, 11.8, 3.5,
             f"• Test promotions with a comparison group before increasing stock.\n"
             f"• Review inventory for the {r['n_priority']} priority meals, starting with {lead}.\n"
             f"• Evaluate discounts using demand, revenue, and margin in a controlled pilot.\n"
             f"• Use forecasts as a purchasing input; validation MAE {r['mae_rf']:.1f} vs baseline {r['mae_base']:.1f}.", 20)
    add_text(slide, 0.8, 5.5, 11.7, 1.0,
             "Limits: promotions were not randomized; costs and margins are unavailable; coded dates and cities limit seasonal interpretation.",
             15, False, (90, 104, 115))
    prs.save(ROOT / "reports" / "presentation.pptx")


if __name__ == "__main__":
    export_html()
    export_docx()
    export_pptx()

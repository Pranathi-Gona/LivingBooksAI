"""
styles_helper.py - Document styling, header/footer, typography, and layout helpers
for Anurag University Test Item Bank.
"""

import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

# Academic Palette
COLOR_PRIMARY_NAVY = "002B49"       # Anurag University Primary Deep Navy
COLOR_SECONDARY_BLUE = "0B5394"     # Accent Academic Blue
COLOR_SLATE_HEADER = "1E293B"       # Dark Slate for Headings
COLOR_CHARCOAL_TEXT = "1A1A1A"      # Off-black readable text
COLOR_BG_LIGHT = "F1F5F9"           # Soft slate tint
COLOR_BG_LIGHT_BLUE = "EBF3FA"      # Subtle blue callout tint
COLOR_BORDER = "CBD5E1"             # Clean table border gray
COLOR_CODE_BG = "F8FAFC"            # Code/Pseudocode background
COLOR_SUCCESS_GREEN = "166534"      # Green for correct checks
COLOR_WARN_AMBER = "B45309"         # Amber accent

def setup_page_layout(doc):
    """Sets A4 page size with standard 1-inch margins and different first page."""
    for section in doc.sections:
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.header_distance = Inches(0.5)
        section.footer_distance = Inches(0.5)
        section.different_first_page_header_footer = True

    # Base 'Normal' style configuration
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(11)
    font.color.rgb = RGBColor(0x1A, 0x1A, 0x1A)
    style.paragraph_format.line_spacing = 1.15
    style.paragraph_format.space_after = Pt(3)
    style.paragraph_format.space_before = Pt(0)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    """Sets cell margins (padding) in dxa."""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(r'''
        <w:tcMar {} >
            <w:top w:w="{}" w:type="dxa"/>
            <w:bottom w:w="{}" w:type="dxa"/>
            <w:left w:w="{}" w:type="dxa"/>
            <w:right w:w="{}" w:type="dxa"/>
        </w:tcMar>
    '''.format(nsdecls('w'), top, bottom, left, right))
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex):
    """Applies background color to a table cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(r'<w:shd {} w:fill="{}"/>'.format(nsdecls('w'), color_hex))
    tcPr.append(shd)

def set_table_borders(table, color="CBD5E1", sz="4", val="single"):
    """Applies clean subtle borders to a table."""
    tblPr = table._tbl.tblPr
    borders = parse_xml(r'''
        <w:tblBorders {} >
            <w:top w:val="{}" w:sz="{}" w:space="0" w:color="{}"/>
            <w:left w:val="{}" w:sz="{}" w:space="0" w:color="{}"/>
            <w:bottom w:val="{}" w:sz="{}" w:space="0" w:color="{}"/>
            <w:right w:val="{}" w:sz="{}" w:space="0" w:color="{}"/>
            <w:insideH w:val="{}" w:sz="{}" w:space="0" w:color="{}"/>
            <w:insideV w:val="{}" w:sz="{}" w:space="0" w:color="{}"/>
        </w:tblBorders>
    '''.format(nsdecls('w'), val, sz, color, val, sz, color, val, sz, color, val, sz, color, val, sz, color, val, sz, color))
    tblPr.append(borders)

def add_header_footer(section):
    """Adds formal running academic header and page number footer to subsequent pages."""
    # Header on subsequent pages
    header = section.header
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hp.paragraph_format.space_after = Pt(2)
    hrun1 = hp.add_run("ANURAG UNIVERSITY  |  Department of CSE  |  EMA2221: Fundamentals of Computer Algorithms")
    hrun1.font.name = "Times New Roman"
    hrun1.font.size = Pt(8.5)
    hrun1.font.italic = True
    hrun1.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    # Add a thin line under header paragraph via XML
    pPr = hp._p.get_or_add_pPr()
    pbdr = parse_xml(r'''
        <w:pBdr {} >
            <w:bottom w:val="single" w:sz="6" w:space="2" w:color="002B49"/>
        </w:pBdr>
    '''.format(nsdecls('w')))
    pPr.append(pbdr)

    # Footer on subsequent pages
    footer = section.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    
    # Left part of footer
    frun_left = fp.add_run("Test Item Bank  ::  B.Tech II-II CSE (Autonomous)")
    frun_left.font.name = "Times New Roman"
    frun_left.font.size = Pt(8.5)
    frun_left.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    # Right align spacer tab
    frun_tab = fp.add_run("\t\tPage ")
    frun_tab.font.name = "Times New Roman"
    frun_tab.font.size = Pt(8.5)
    frun_tab.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    # Add page number XML field
    fldSimple = OxmlElement('w:fldSimple')
    fldSimple.set(qn('w:instr'), 'PAGE')
    fp._p.append(fldSimple)

def add_title_block(doc):
    """Creates the official Anurag University academic header block on page 1."""
    # University Name
    p_uni = doc.add_paragraph()
    p_uni.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_uni.paragraph_format.space_before = Pt(6)
    p_uni.paragraph_format.space_after = Pt(2)
    run_uni = p_uni.add_run("ANURAG UNIVERSITY")
    run_uni.font.name = "Times New Roman"
    run_uni.font.size = Pt(20)
    run_uni.font.bold = True
    run_uni.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)

    # Accreditation / Autonomous status
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(2)
    run_sub = p_sub.add_run("(An Autonomous Institution Approved by AICTE, Accredited by NAAC 'A+' Grade, NBA)")
    run_sub.font.name = "Times New Roman"
    run_sub.font.size = Pt(9.5)
    run_sub.font.italic = True
    run_sub.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    # Department
    p_dept = doc.add_paragraph()
    p_dept.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_dept.paragraph_format.space_before = Pt(0)
    p_dept.paragraph_format.space_after = Pt(8)
    run_dept = p_dept.add_run("DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING")
    run_dept.font.name = "Times New Roman"
    run_dept.font.size = Pt(13)
    run_dept.font.bold = True
    run_dept.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    # Decorative double divider line
    pPr = p_dept._p.get_or_add_pPr()
    pbdr = parse_xml(r'''
        <w:pBdr {} >
            <w:bottom w:val="double" w:sz="12" w:space="4" w:color="002B49"/>
        </w:pBdr>
    '''.format(nsdecls('w')))
    pPr.append(pbdr)

    # Document Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(12)
    p_title.paragraph_format.space_after = Pt(2)
    run_title = p_title.add_run("TEST ITEM BANK")
    run_title.font.name = "Times New Roman"
    run_title.font.size = Pt(16)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)

    # Sub-title
    p_desc = doc.add_paragraph()
    p_desc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_desc.paragraph_format.space_before = Pt(0)
    p_desc.paragraph_format.space_after = Pt(12)
    run_desc = p_desc.add_run("Comprehensive Academic Assessment Repository (Units I – V) with Complete Model Solutions")
    run_desc.font.name = "Times New Roman"
    run_desc.font.size = Pt(10.5)
    run_desc.font.italic = True
    run_desc.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

    # Metadata Table
    table = doc.add_table(rows=4, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table, color="002B49", sz="6", val="single")

    meta_info = [
        [("Subject Name:", " Fundamentals of Computer Algorithms"), ("Subject Code:", " EMA2221")],
        [("Programme:", " B.Tech (Bachelor of Technology)"), ("Department:", " Computer Science and Engineering")],
        [("Year / Semester:", " II Year / II Semester"), ("Course Type:", " Professional Core Course (PCC)")],
        [("Academic Standard:", " Faculty Submission / End-Sem Question Bank"), ("Document Scope:", " 5 Units • 7 Sections/Unit • Complete Solutions")]
    ]

    col_widths = [Inches(3.1), Inches(3.1)]
    for r_idx, row_data in enumerate(meta_info):
        for c_idx, (label, val) in enumerate(row_data):
            cell = table.cell(r_idx, c_idx)
            cell.width = col_widths[c_idx]
            set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
            if r_idx % 2 == 0:
                set_cell_shading(cell, "F8FAFC")
            else:
                set_cell_shading(cell, "FFFFFF")
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(0)
            r_label = p.add_run(label)
            r_label.font.name = "Times New Roman"
            r_label.font.size = Pt(10)
            r_label.font.bold = True
            r_label.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)
            
            r_val = p.add_run(val)
            r_val.font.name = "Times New Roman"
            r_val.font.size = Pt(10)
            r_val.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    # Note on Question Bank Architecture
    p_note = doc.add_paragraph()
    p_note.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_note.paragraph_format.space_before = Pt(10)
    p_note.paragraph_format.space_after = Pt(14)
    r_nhead = p_note.add_run("Document Overview & Academic Scheme: ")
    r_nhead.font.name = "Times New Roman"
    r_nhead.font.size = Pt(9.5)
    r_nhead.font.bold = True
    r_nhead.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)

    r_nbody = p_note.add_run(
        "This Test Item Bank has been systematically designed in strict conformance with the Anurag University B.Tech CSE syllabus for EMA2221. "
        "Each unit features seven balanced assessment categories: Section A (15 Multiple Choice Questions), Section B (5 Fill in the Blanks), "
        "Section C (5 True/False Statements), Section D (10 Short Answer Questions), Section E (10 Long Answer Descriptive Questions), "
        "Section F (5 Algorithm & Pseudocode Questions), and Section G (5 Numerical & Step-by-Step Problem-Solving Questions). "
        "Every unit concludes with an exhaustive, faculty-grade ANSWER KEY AND SOLUTIONS section containing fully verified answers, "
        "analytical derivations, model pseudocode, and complete intermediate calculation tables."
    )
    r_nbody.font.name = "Times New Roman"
    r_nbody.font.size = Pt(9.5)
    r_nbody.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

def add_unit_heading(doc, unit_roman, unit_title, topics_list):
    """Adds a major Unit banner with topic summary."""
    p_banner = doc.add_paragraph()
    p_banner.paragraph_format.space_before = Pt(14)
    p_banner.paragraph_format.space_after = Pt(4)
    p_banner.paragraph_format.keep_with_next = True
    
    # Styled text
    run_u = p_banner.add_run(f"UNIT {unit_roman} – {unit_title.upper()}\n")
    run_u.font.name = "Times New Roman"
    run_u.font.size = Pt(15)
    run_u.font.bold = True
    run_u.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)

    # Bottom border for Unit Heading
    pPr = p_banner._p.get_or_add_pPr()
    pbdr = parse_xml(r'''
        <w:pBdr {} >
            <w:bottom w:val="single" w:sz="16" w:space="4" w:color="002B49"/>
        </w:pBdr>
    '''.format(nsdecls('w')))
    pPr.append(pbdr)

    # Topics covered callout table
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.27)
    set_cell_margins(cell, top=70, bottom=70, left=100, right=100)
    set_cell_shading(cell, COLOR_BG_LIGHT)
    
    # Border on left only
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(r'''
        <w:tcBorders {} >
            <w:top w:val="none"/>
            <w:left w:val="single" w:sz="24" w:space="0" w:color="002B49"/>
            <w:bottom w:val="none"/>
            <w:right w:val="none"/>
        </w:tcBorders>
    '''.format(nsdecls('w')))
    tcPr.append(tcBorders)

    cp = cell.paragraphs[0]
    cp.paragraph_format.space_after = Pt(0)
    cp.paragraph_format.line_spacing = 1.15
    rt_label = cp.add_run("Prescribed Syllabus Topics Covered: ")
    rt_label.font.name = "Times New Roman"
    rt_label.font.size = Pt(9.5)
    rt_label.font.bold = True
    rt_label.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)

    rt_topics = cp.add_run(" • ".join(topics_list))
    rt_topics.font.name = "Times New Roman"
    rt_topics.font.size = Pt(9)
    rt_topics.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_before = Pt(4)
    p_spacer.paragraph_format.space_after = Pt(4)

def add_section_heading(doc, sec_letter, sec_title, q_count_str):
    """Adds a formal section heading."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True

    run = p.add_run(f"SECTION {sec_letter} – {sec_title.upper()} ({q_count_str})")
    run.font.name = "Times New Roman"
    run.font.size = Pt(12.5)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)

    pPr = p._p.get_or_add_pPr()
    pbdr = parse_xml(r'''
        <w:pBdr {} >
            <w:bottom w:val="single" w:sz="6" w:space="2" w:color="CBD5E1"/>
        </w:pBdr>
    '''.format(nsdecls('w')))
    pPr.append(pbdr)

def add_solution_heading(doc, unit_roman, unit_title):
    """Adds the major Answer Key & Detailed Solutions banner."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.keep_with_next = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    run = p.add_run(f"UNIT {unit_roman} – ANSWER KEY AND DETAILED SOLUTIONS")
    run.font.name = "Times New Roman"
    run.font.size = Pt(13.5)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)

    pPr = p._p.get_or_add_pPr()
    pbdr = parse_xml(r'''
        <w:pBdr {} >
            <w:top w:val="single" w:sz="10" w:space="4" w:color="002B49"/>
            <w:bottom w:val="single" w:sz="10" w:space="4" w:color="002B49"/>
        </w:pBdr>
    '''.format(nsdecls('w')))
    pPr.append(pbdr)

def add_code_block(doc, code_str):
    """Adds a formatted pseudocode / algorithm block with monospace font and gray box."""
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.27)
    set_cell_margins(cell, top=70, bottom=70, left=100, right=100)
    set_cell_shading(cell, COLOR_CODE_BG)
    
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(r'''
        <w:tcBorders {} >
            <w:top w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
            <w:left w:val="single" w:sz="18" w:space="0" w:color="002B49"/>
            <w:bottom w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
            <w:right w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
        </w:tcBorders>
    '''.format(nsdecls('w')))
    tcPr.append(tcBorders)

    cp = cell.paragraphs[0]
    cp.paragraph_format.space_after = Pt(0)
    cp.paragraph_format.line_spacing = 1.05
    run = cp.add_run(code_str.strip())
    run.font.name = "Courier New"
    run.font.size = Pt(9.5)
    run.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_before = Pt(2)
    p_spacer.paragraph_format.space_after = Pt(2)

def add_mcq_item(doc, q_num, question_text, options):
    """Adds an MCQ item with question text and 4 options A, B, C, D."""
    p_q = doc.add_paragraph()
    p_q.paragraph_format.space_before = Pt(4)
    p_q.paragraph_format.space_after = Pt(2)
    p_q.paragraph_format.keep_with_next = True
    
    rq_num = p_q.add_run(f"Q{q_num}. ")
    rq_num.font.name = "Times New Roman"
    rq_num.font.size = Pt(11)
    rq_num.font.bold = True
    rq_num.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)

    rq_txt = p_q.add_run(question_text)
    rq_txt.font.name = "Times New Roman"
    rq_txt.font.size = Pt(11)

    # 4 options formatted neatly
    opt_labels = ["A", "B", "C", "D"]
    for idx, opt_text in enumerate(options):
        p_opt = doc.add_paragraph()
        p_opt.paragraph_format.left_indent = Inches(0.25)
        p_opt.paragraph_format.space_before = Pt(0)
        p_opt.paragraph_format.space_after = Pt(1)
        
        ro_lbl = p_opt.add_run(f"({opt_labels[idx]}) ")
        ro_lbl.font.name = "Times New Roman"
        ro_lbl.font.size = Pt(10.5)
        ro_lbl.font.bold = True
        ro_lbl.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

        ro_txt = p_opt.add_run(opt_text)
        ro_txt.font.name = "Times New Roman"
        ro_txt.font.size = Pt(10.5)

def add_numbered_item(doc, q_num, question_text, prefix="Q"):
    """Adds a standard numbered question paragraph."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.first_line_indent = Inches(-0.25)

    r_num = p.add_run(f"{prefix}{q_num}. ")
    r_num.font.name = "Times New Roman"
    r_num.font.size = Pt(11)
    r_num.font.bold = True
    r_num.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)

    r_txt = p.add_run(question_text)
    r_txt.font.name = "Times New Roman"
    r_txt.font.size = Pt(11)

def add_solution_item(doc, q_num, sol_text, label_prefix="Ans Q"):
    """Adds a detailed solution item with bold header."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(5)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.first_line_indent = Inches(-0.25)

    r_lbl = p.add_run(f"{label_prefix}{q_num}: ")
    r_lbl.font.name = "Times New Roman"
    r_lbl.font.size = Pt(11)
    r_lbl.font.bold = True
    r_lbl.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)

    r_txt = p.add_run(sol_text)
    r_txt.font.name = "Times New Roman"
    r_txt.font.size = Pt(11)

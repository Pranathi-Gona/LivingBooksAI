"""
generate_doc.py - Assembles the complete Anurag University Test Item Bank .docx document.
"""

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

from styles_helper import (
    setup_page_layout,
    add_header_footer,
    add_title_block,
    add_unit_heading,
    add_section_heading,
    add_solution_heading,
    add_code_block,
    add_mcq_item,
    add_numbered_item,
    add_solution_item,
    set_cell_margins,
    set_cell_shading,
    set_table_borders,
    COLOR_PRIMARY_NAVY,
    COLOR_BG_LIGHT,
    COLOR_BORDER
)

import unit1_data
import unit2_data
import unit3_data
import unit4_data
import unit5_data

def build_mcq_solution_table(doc, mcq_solutions):
    """Builds a beautiful 3-column table for MCQ solutions."""
    tbl = doc.add_table(rows=len(mcq_solutions) + 1, cols=3)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl, color="CBD5E1", sz="4", val="single")

    col_widths = [Inches(0.8), Inches(1.2), Inches(4.27)]
    headers = ["Q.No", "Answer", "Key Concept & Technical Justification"]

    # Header Row
    hdr_row = tbl.rows[0]
    for c_idx, title in enumerate(headers):
        cell = hdr_row.cells[c_idx]
        cell.width = col_widths[c_idx]
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        set_cell_shading(cell, COLOR_PRIMARY_NAVY)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx < 2 else WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_after = Pt(0)
        run = p.add_run(title)
        run.font.name = "Times New Roman"
        run.font.size = Pt(10)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    # Data Rows
    for r_idx, (opt, justification) in enumerate(mcq_solutions):
        row = tbl.rows[r_idx + 1]
        
        # Col 0: Q.No
        c0 = row.cells[0]
        c0.width = col_widths[0]
        set_cell_margins(c0, top=60, bottom=60, left=80, right=80)
        if (r_idx + 1) % 2 == 1:
            set_cell_shading(c0, "F8FAFC")
        p0 = c0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p0.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(f"Q{r_idx + 1}")
        r0.font.name = "Times New Roman"
        r0.font.size = Pt(9.5)
        r0.font.bold = True
        r0.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)

        # Col 1: Answer
        c1 = row.cells[1]
        c1.width = col_widths[1]
        set_cell_margins(c1, top=60, bottom=60, left=80, right=80)
        if (r_idx + 1) % 2 == 1:
            set_cell_shading(c1, "F8FAFC")
        p1 = c1.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p1.paragraph_format.space_after = Pt(0)
        r1 = p1.add_run(f"Option ({opt})")
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(9.5)
        r1.font.bold = True
        r1.font.color.rgb = RGBColor(0x16, 0x65, 0x34)

        # Col 2: Justification
        c2 = row.cells[2]
        c2.width = col_widths[2]
        set_cell_margins(c2, top=60, bottom=60, left=100, right=100)
        if (r_idx + 1) % 2 == 1:
            set_cell_shading(c2, "F8FAFC")
        p2 = c2.paragraphs[0]
        p2.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p2.paragraph_format.space_after = Pt(0)
        p2.paragraph_format.line_spacing = 1.12
        r2 = p2.add_run(justification)
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = RGBColor(0x1A, 0x1A, 0x1A)

    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_before = Pt(4)
    p_spacer.paragraph_format.space_after = Pt(4)

def render_unit(doc, unit_roman, unit_title, data_module):
    """Renders a complete Unit with all 7 Question sections followed by Answer Key & Solutions."""
    # Unit Title and Topics
    add_unit_heading(doc, unit_roman, unit_title, data_module.TOPICS)

    # Section A: MCQs (15 questions)
    add_section_heading(doc, "A", "Multiple Choice Questions", "15 Questions")
    for idx, item in enumerate(data_module.MCQS):
        add_mcq_item(doc, idx + 1, item["q"], item["opts"])

    # Section B: Fill in the Blanks (5 questions)
    add_section_heading(doc, "B", "Fill in the Blanks", "5 Questions")
    for idx, prompt in enumerate(data_module.FITB):
        add_numbered_item(doc, idx + 1, prompt, prefix="Q")

    # Section C: True or False (5 questions)
    add_section_heading(doc, "C", "True or False", "5 Statements")
    for idx, item in enumerate(data_module.TF):
        prompt_with_choice = f"{item['q']}   [ True / False ]"
        add_numbered_item(doc, idx + 1, prompt_with_choice, prefix="Q")

    # Section D: Short Answer Questions (10 questions)
    add_section_heading(doc, "D", "Short Answer Questions", "10 Questions")
    for idx, prompt in enumerate(data_module.SHORT_QS):
        add_numbered_item(doc, idx + 1, prompt, prefix="Q")

    # Section E: Long Answer Questions (10 questions)
    add_section_heading(doc, "E", "Long Answer Questions", "10 Questions")
    for idx, prompt in enumerate(data_module.LONG_QS):
        add_numbered_item(doc, idx + 1, prompt, prefix="Q")

    # Section F: Algorithm and Pseudocode Questions (5 questions)
    add_section_heading(doc, "F", "Algorithm and Pseudocode Questions", "5 Questions")
    for idx, prompt in enumerate(data_module.ALGO_QS):
        add_numbered_item(doc, idx + 1, prompt, prefix="Q")

    # Section G: Numerical and Problem-Solving Questions (5 questions)
    add_section_heading(doc, "G", "Numerical and Problem-Solving Questions", "5 Questions")
    for idx, prompt in enumerate(data_module.NUM_QS):
        add_numbered_item(doc, idx + 1, prompt, prefix="Q")

    # Page Break before Answer Key and Solutions
    doc.add_page_break()

    # Major Solutions Banner
    add_solution_heading(doc, unit_roman, unit_title)

    # Solutions for Section A: MCQs (Structured Table)
    p_secA = doc.add_paragraph()
    p_secA.paragraph_format.space_before = Pt(8)
    p_secA.paragraph_format.space_after = Pt(4)
    run_secA = p_secA.add_run("SECTION A – MULTIPLE CHOICE QUESTIONS (ANSWER KEY & CONCEPT JUSTIFICATIONS)")
    run_secA.font.name = "Times New Roman"
    run_secA.font.size = Pt(11)
    run_secA.font.bold = True
    run_secA.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)
    build_mcq_solution_table(doc, data_module.MCQ_SOLUTIONS)

    # Solutions for Section B: Fill in the Blanks
    p_secB = doc.add_paragraph()
    p_secB.paragraph_format.space_before = Pt(8)
    p_secB.paragraph_format.space_after = Pt(4)
    run_secB = p_secB.add_run("SECTION B – FILL IN THE BLANKS (VERIFIED ANSWERS)")
    run_secB.font.name = "Times New Roman"
    run_secB.font.size = Pt(11)
    run_secB.font.bold = True
    run_secB.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)
    for idx, sol in enumerate(data_module.FITB_SOLUTIONS):
        add_solution_item(doc, idx + 1, sol, label_prefix="Ans Q")

    # Solutions for Section C: True or False
    p_secC = doc.add_paragraph()
    p_secC.paragraph_format.space_before = Pt(10)
    p_secC.paragraph_format.space_after = Pt(4)
    run_secC = p_secC.add_run("SECTION C – TRUE OR FALSE (ANSWERS & TECHNICAL EXPLANATIONS)")
    run_secC.font.name = "Times New Roman"
    run_secC.font.size = Pt(11)
    run_secC.font.bold = True
    run_secC.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)
    for idx, item in enumerate(data_module.TF_SOLUTIONS):
        val, exp = item
        sol_text = f"{val}. Explanation: {exp}"
        add_solution_item(doc, idx + 1, sol_text, label_prefix="Ans Q")

    # Solutions for Section D: Short Answer Questions
    p_secD = doc.add_paragraph()
    p_secD.paragraph_format.space_before = Pt(10)
    p_secD.paragraph_format.space_after = Pt(4)
    run_secD = p_secD.add_run("SECTION D – SHORT ANSWER QUESTIONS (MODEL ANSWERS)")
    run_secD.font.name = "Times New Roman"
    run_secD.font.size = Pt(11)
    run_secD.font.bold = True
    run_secD.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)
    for idx, sol in enumerate(data_module.SHORT_SOLUTIONS):
        add_solution_item(doc, idx + 1, sol, label_prefix="Ans Q")

    # Solutions for Section E: Long Answer Questions
    p_secE = doc.add_paragraph()
    p_secE.paragraph_format.space_before = Pt(12)
    p_secE.paragraph_format.space_after = Pt(4)
    run_secE = p_secE.add_run("SECTION E – LONG ANSWER QUESTIONS (COMPREHENSIVE MODEL SOLUTIONS)")
    run_secE.font.name = "Times New Roman"
    run_secE.font.size = Pt(11)
    run_secE.font.bold = True
    run_secE.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)
    for idx, sol in enumerate(data_module.LONG_SOLUTIONS):
        # Long answers may contain multiple lines or code fragments
        p_num = doc.add_paragraph()
        p_num.paragraph_format.space_before = Pt(8)
        p_num.paragraph_format.space_after = Pt(2)
        p_num.paragraph_format.keep_with_next = True
        r_lbl = p_num.add_run(f"Detailed Solution for Long Answer Question {idx + 1}:")
        r_lbl.font.name = "Times New Roman"
        r_lbl.font.size = Pt(11)
        r_lbl.font.bold = True
        r_lbl.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)

        # Body paragraphs
        lines = sol.split("\n")
        in_code = False
        code_buf = []

        for line in lines:
            if line.strip().startswith("Algorithm ") or line.strip().startswith("//") or line.strip().startswith("Line ") or "{" in line or "}" in line or "while (" in line or "for (" in line:
                in_code = True
                code_buf.append(line)
            else:
                if in_code and code_buf:
                    add_code_block(doc, "\n".join(code_buf))
                    code_buf = []
                    in_code = False
                p_line = doc.add_paragraph()
                p_line.paragraph_format.space_before = Pt(0)
                p_line.paragraph_format.space_after = Pt(2)
                p_line.paragraph_format.line_spacing = 1.15
                p_line.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                run_l = p_line.add_run(line)
                run_l.font.name = "Times New Roman"
                run_l.font.size = Pt(10.5)
                if line.strip().startswith("1.") or line.strip().startswith("2.") or line.strip().startswith("3.") or line.strip().startswith("Theorem:") or line.strip().startswith("Proof:"):
                    run_l.font.bold = True
                    run_l.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)
        if in_code and code_buf:
            add_code_block(doc, "\n".join(code_buf))

    # Solutions for Section F: Algorithm and Pseudocode Questions
    p_secF = doc.add_paragraph()
    p_secF.paragraph_format.space_before = Pt(12)
    p_secF.paragraph_format.space_after = Pt(4)
    run_secF = p_secF.add_run("SECTION F – ALGORITHM AND PSEUDOCODE QUESTIONS (FORMAL SPECIFICATIONS)")
    run_secF.font.name = "Times New Roman"
    run_secF.font.size = Pt(11)
    run_secF.font.bold = True
    run_secF.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)
    for idx, sol in enumerate(data_module.ALGO_SOLUTIONS):
        p_num = doc.add_paragraph()
        p_num.paragraph_format.space_before = Pt(6)
        p_num.paragraph_format.space_after = Pt(2)
        r_lbl = p_num.add_run(f"Algorithm & Pseudocode Specification {idx + 1}:")
        r_lbl.font.name = "Times New Roman"
        r_lbl.font.size = Pt(11)
        r_lbl.font.bold = True
        r_lbl.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)
        add_code_block(doc, sol)

    # Solutions for Section G: Numerical and Problem-Solving Questions
    p_secG = doc.add_paragraph()
    p_secG.paragraph_format.space_before = Pt(12)
    p_secG.paragraph_format.space_after = Pt(4)
    run_secG = p_secG.add_run("SECTION G – NUMERICAL AND PROBLEM-SOLVING QUESTIONS (STEP-BY-STEP SOLUTIONS)")
    run_secG.font.name = "Times New Roman"
    run_secG.font.size = Pt(11)
    run_secG.font.bold = True
    run_secG.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)
    for idx, sol in enumerate(data_module.NUM_SOLUTIONS):
        p_num = doc.add_paragraph()
        p_num.paragraph_format.space_before = Pt(8)
        p_num.paragraph_format.space_after = Pt(2)
        r_lbl = p_num.add_run(f"Complete Step-by-Step Solution for Problem {idx + 1}:")
        r_lbl.font.name = "Times New Roman"
        r_lbl.font.size = Pt(11)
        r_lbl.font.bold = True
        r_lbl.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)

        # Render problem solution text cleanly
        p_sol = doc.add_paragraph()
        p_sol.paragraph_format.space_before = Pt(0)
        p_sol.paragraph_format.space_after = Pt(4)
        p_sol.paragraph_format.line_spacing = 1.15
        p_sol.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        
        # Check if text has tabular or trace blocks
        lines = sol.split("\n")
        in_trace = False
        trace_buf = []

        for line in lines:
            if "---" in line or "|" in line or line.strip().startswith("parent:") or line.strip().startswith("Index:") or line.strip().startswith("dist =") or line.strip().startswith("Keys:") or line.strip().startswith("Time ["):
                in_trace = True
                trace_buf.append(line)
            else:
                if in_trace and trace_buf:
                    add_code_block(doc, "\n".join(trace_buf))
                    trace_buf = []
                    in_trace = False
                p_l = doc.add_paragraph()
                p_l.paragraph_format.space_before = Pt(0)
                p_l.paragraph_format.space_after = Pt(2)
                p_l.paragraph_format.line_spacing = 1.15
                r_l = p_l.add_run(line)
                r_l.font.name = "Times New Roman"
                r_l.font.size = Pt(10)
                if line.strip().startswith("Step ") or line.strip().startswith("Iteration ") or line.strip().startswith("Pass ") or line.strip().startswith("Final ") or line.strip().startswith("Total "):
                    r_l.font.bold = True
                    r_l.font.color.rgb = RGBColor(0x00, 0x2B, 0x49)
        if in_trace and trace_buf:
            add_code_block(doc, "\n".join(trace_buf))

def main():
    print("Initializing Document Generation...")
    doc = docx.Document()
    setup_page_layout(doc)
    add_header_footer(doc.sections[0])

    # 1. Document Title and Metadata Block on Page 1
    add_title_block(doc)

    # 2. Render all Five Units
    units = [
        ("I", "Introduction", unit1_data),
        ("II", "Divide and Conquer", unit2_data),
        ("III", "Sets", unit3_data),
        ("IV", "Graphs", unit4_data),
        ("V", "Greedy Method", unit5_data)
    ]

    for unit_roman, unit_title, data_module in units:
        print(f"Rendering Unit {unit_roman}: {unit_title}...")
        doc.add_page_break()
        render_unit(doc, unit_roman, unit_title, data_module)

    output_filename = "Fundamentals_of_Computer_Algorithms_Unit_Wise_Test_Item_Bank_Anurag_University.docx"
    output_path = os.path.abspath(output_filename)
    print(f"Saving document to {output_path}...")
    doc.save(output_path)
    print(f"Document successfully created! File size: {os.path.getsize(output_path)} bytes.")

if __name__ == "__main__":
    main()

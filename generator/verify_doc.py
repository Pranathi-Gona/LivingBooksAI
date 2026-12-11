"""
verify_doc.py - Validates the complete structure, counts, and styles of the generated DOCX.
"""

import docx

doc = docx.Document("Fundamentals_of_Computer_Algorithms_Unit_Wise_Test_Item_Bank_Anurag_University.docx")

print(f"Total Paragraphs: {len(doc.paragraphs)}")
print(f"Total Tables: {len(doc.tables)}")

units = ["UNIT I", "UNIT II", "UNIT III", "UNIT IV", "UNIT V"]
unit_counts = {u: 0 for u in units}
solution_counts = {u: 0 for u in units}

sections = ["SECTION A", "SECTION B", "SECTION C", "SECTION D", "SECTION E", "SECTION F", "SECTION G"]
sec_counts = {s: 0 for s in sections}

for p in doc.paragraphs:
    txt = p.text.strip()
    for u in units:
        if u in txt and "ANSWER KEY" not in txt and "–" in txt:
            unit_counts[u] += 1
        if u in txt and "ANSWER KEY" in txt:
            solution_counts[u] += 1
    for s in sections:
        if txt.startswith(s):
            sec_counts[s] += 1

print("\n--- UNIT HEADINGS FOUND ---")
for u, c in unit_counts.items():
    print(f"  {u}: {c}")

print("\n--- SOLUTION HEADINGS FOUND ---")
for u, c in solution_counts.items():
    print(f"  {u} Solutions: {c}")

print("\n--- SECTION HEADINGS FOUND ---")
for s, c in sec_counts.items():
    print(f"  {s}: {c} (Expected: 5, one per unit)")

# Check MCQ solution tables
mcq_tables = 0
for tbl in doc.tables:
    if len(tbl.columns) == 3 and tbl.rows[0].cells[0].text.strip() == "Q.No":
        mcq_tables += 1

print(f"\nMCQ Solution Tables Found: {mcq_tables} (Expected: 5)")

# Check document properties
section = doc.sections[0]
print(f"\nPage Margins: Top={section.top_margin.inches}in, Bottom={section.bottom_margin.inches}in, Left={section.left_margin.inches}in, Right={section.right_margin.inches}in")
print(f"Page Dimensions: Width={section.page_width.inches}in, Height={section.page_height.inches}in")
print(f"Different First Page: {section.different_first_page_header_footer}")

print("\nVerification complete!")

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocumentTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT

def create_assignment_pdf():
    doc = SimpleDocumentTemplate("Sapphire_DI_Assignment.pdf", pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    # --- Custom Styles ---
    title_style = ParagraphStyle('Title', parent=styles['Title'], alignment=TA_CENTER, fontSize=16, spaceAfter=12)
    subtitle_style = ParagraphStyle('Subtitle', parent=styles['Heading2'], alignment=TA_CENTER, fontSize=12, spaceAfter=20)
    header_style = ParagraphStyle('Header', parent=styles['Heading2'], fontSize=13, spaceBefore=15, spaceAfter=8, textColor=colors.darkblue)
    normal_style = ParagraphStyle('Normal_Justified', parent=styles['Normal'], alignment=TA_JUSTIFY, spaceAfter=6, fontSize=11)
    list_style = ParagraphStyle('List_Item', parent=styles['Normal'], alignment=TA_LEFT, leftIndent=20, spaceAfter=4, fontSize=11)

    # --- Title Page ---
    story.append(Paragraph("COMSATS UNIVERSITY ISLAMABAD - LAHORE CAMPUS", title_style))
    story.append(Paragraph("DEPARTMENT OF MANAGEMENT SCIENCES", subtitle_style))
    story.append(Spacer(1, 20))
    story.append(Paragraph("ORGANIZATIONAL BEHAVIOUR", title_style))
    story.append(Spacer(1, 10))
    story.append(Paragraph("<b>TOPIC:</b> How Sapphire Textile Mills Limited counter diversity in an organization", subtitle_style))
    story.append(Spacer(1, 40))

    # Student Details
    story.append(Paragraph("<b>Submitted By:</b>", normal_style))
    students = [
        "ABDUL AHAD (FA24-BBA-002)",
        "MUHAMMAD AHMAD (FA24-BBA-032)",
        "ZIA UR RASOOL (FA24-BBA-062)",
        "IQRA BEBE (FA24-BBA-119)",
        "ISRAR AHMAD (FA24-BBA-152)"
    ]
    for student in students:
        story.append(Paragraph(student, list_style))

    story.append(Spacer(1, 20))
    story.append(Paragraph("<b>Submitted To:</b> PROF. Amina Hameed", normal_style))
    story.append(Paragraph("<b>Date:</b> 12-DEC-2025", normal_style))
    story.append(PageBreak())

    # --- Content ---

    # 1. Introduction
    story.append(Paragraph("1. Introduction", header_style))
    story.append(Paragraph("<b>Overview of Diversity & Inclusion (D&I):</b>", normal_style))
    story.append(Paragraph("<b>Diversity:</b> The differences that exist among people within a workplace, school, or society. These include gender, age, religion, language, abilities, education level, and cognitive diversity (thinking styles). A diverse environment brings unique ideas and innovation.", normal_style))
    story.append(Paragraph("<b>Inclusion:</b> Creating a work environment where all individuals feel respected, valued, and fully supported. It involves removing discrimination and ensuring equal access to opportunities and resources.", normal_style))

    # 2. Org Intro
    story.append(Paragraph("2. Brief Introduction of the Selected Organization", header_style))
    story.append(Paragraph("Sapphire in Pakistan refers to the Sapphire Group (Sapphire Textile Mills Limited - STML). Founded in 1969, it is a vertically integrated textile giant involved in spinning, processing, printing, and retail.", normal_style))
    story.append(Paragraph("<b>History:</b> Founded by Haji Muhammad Din in 1940 (Calcutta) and moved to Pakistan in 1947. The textile mill in Kotri was established in 1971. In 2014, Sapphire Retail was launched by Nabeel Abdullah.", normal_style))

    # 3. Approach
    story.append(Paragraph("3. Organizational Diversity & Inclusion Approach", header_style))
    story.append(Paragraph("<b>Values:</b> Sapphire believes in fairness, equality, and respect regardless of gender, age, religion, or disability. 'Inclusion and Collaboration' and 'Equality and Opportunity' are core values.", normal_style))
    story.append(Paragraph("<b>Goals:</b> The Gender Balance Strategy (2025 & 2030) focuses on reducing gender gaps and increasing female representation in leadership. They report a 51% rise in gender diversity since 2023.", normal_style))
    story.append(Paragraph("<b>Policies:</b> The Code of Conduct strictly prohibits discrimination. Policies include flexible schedules, onsite daycare, and a formal 'Speak Out' mechanism.", normal_style))

    # 4. Initiatives
    story.append(Paragraph("4. Specific D&I Programs and Initiatives", header_style))
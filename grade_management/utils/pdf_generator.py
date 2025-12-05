"""
PDF generation utility for grade cards - Exact format matching IIT Madras official document.
"""

from io import BytesIO


def generate_grade_card_pdf(student_data):
    """
    Generate a PDF grade card in the exact format shown in the screenshot.
    Matches IIT Madras official grade card layout with:
    - Header with institution name
    - Student information section
    - Statistics (CGPA, Earned Credits, etc.)
    - Course details with all semesters
    - Space for student photo

    Args:
        student_data: Dict with student_profile, semesters, overall_stats

    Returns:
        BytesIO object containing the PDF
    """
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib import colors
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.platypus import (
            SimpleDocTemplate,
            Table,
            TableStyle,
            Paragraph,
            Spacer,
            Image,
        )
        from reportlab.lib.enums import TA_CENTER, TA_LEFT
    except ImportError:
        # Fallback: generate text if reportlab not available
        return _generate_fallback_pdf(student_data)

    buffer = BytesIO()

    # Create PDF document
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=0.4 * inch,
        leftMargin=0.4 * inch,
        topMargin=0.3 * inch,
        bottomMargin=0.4 * inch,
    )

    # Container for PDF elements
    story = []

    # Styles
    styles = getSampleStyleSheet()

    # Extract data
    profile = student_data.get("student_profile", {})
    stats = student_data.get("overall_stats", {})
    semesters = student_data.get("semesters", [])

    # Header: Logo | Title | Photo
    logo_url = "https://e7.pngegg.com/pngimages/54/748/png-clipart-indian-institute-of-technology-madras-department-of-management-studies-iit-madras-doctor-of-philosophy-student-indian-institutes-of-technology-student-people-logo.png"
    logo_img = None
    try:
        logo_img = Image(logo_url, width=0.8 * inch, height=0.8 * inch)
    except Exception:
        logo_img = Paragraph("", styles["Normal"])

    header_data = [
        [
            logo_img,
            Paragraph(
                "<b>INDIAN INSTITUTE OF TECHNOLOGY MADRAS</b>",
                ParagraphStyle(
                    "HeaderTitle",
                    parent=styles["Normal"],
                    fontSize=18,
                    alignment=TA_CENTER,
                    fontName="Helvetica-Bold",
                    textColor=colors.HexColor("#5959a6"),
                    spaceAfter=5,
                    spaceBefore=0,
                ),
            ),
            "",
        ]
    ]
    header_table = Table(header_data, colWidths=[1.1 * inch, 4.7 * inch, 1.1 * inch])
    header_table.setStyle(
        TableStyle(
            [
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 2),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
                ("BOX", (0, 0), (-1, -1), 0, colors.white),
            ]
        )
    )
    story.append(header_table)
    story.append(Spacer(1, 0.10 * inch))

    # Info block below header
    info_lines = []
    info_lines.append("<b>***Results awaited***</b>")
    info_lines.append(
        f"Roll No: {profile.get('roll_number', '')}    Name: <b>{profile.get('first_name', '')} {profile.get('last_name', '')}</b>"
    )
    info_lines.append(f"Department: {profile.get('department_name', '')}")
    info_lines.append(f"{profile.get('program_name', '')}")
    for line in info_lines:
        story.append(
            Paragraph(
                line,
                ParagraphStyle(
                    "InfoBlock",
                    parent=styles["Normal"],
                    fontSize=10,
                    alignment=TA_LEFT,
                    fontName="Helvetica-Bold" if "b>" in line else "Helvetica",
                ),
            )
        )
    story.append(Spacer(1, 0.10 * inch))

    # Courses Table for all semesters
    for semester in semesters:
        semester_name = semester.get("semester_name", "")
        courses = semester.get("courses", [])

        # Build courses table
        course_data = [
            [
                "Semester",
                "Course Code",
                "Course Title",
                "Credits",
                "Grade",
                "Attendance",
                "Year",
            ]
        ]

        for course in courses:
            grade = course.get("grade", "")
            year = course.get("year", 0)
            year_display = str(year) if year else "-"

            course_data.append(
                [
                    semester_name,
                    course.get("course_code", ""),
                    course.get("course_name", ""),
                    str(course.get("credits", "0")),
                    Paragraph(
                        f"<b>{grade}</b>",
                        ParagraphStyle(
                            "Grade",
                            parent=styles["Normal"],
                            fontSize=9,
                            alignment=TA_CENTER,
                            fontName="Helvetica-Bold",
                        ),
                    ),
                    "Good",
                    year_display,
                ]
            )

        course_table = Table(
            course_data,
            colWidths=[
                0.65 * inch,
                0.7 * inch,
                2.5 * inch,
                0.55 * inch,
                0.45 * inch,
                0.65 * inch,
                0.45 * inch,
            ],
        )

        course_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), colors.white),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
                    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                    ("ALIGN", (2, 0), (2, -1), "LEFT"),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("FONTSIZE", (0, 0), (-1, 0), 8),
                    ("FONTSIZE", (0, 1), (-1, -1), 8),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                    ("TOPPADDING", (0, 0), (-1, -1), 5),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CCCCCC")),
                    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.white]),
                ]
            )
        )

        story.append(course_table)
        story.append(Spacer(1, 0.08 * inch))

    # Footer Notes
    story.append(Spacer(1, 0.12 * inch))

    # End of Statement marker
    story.append(
        Paragraph(
            "<b>*** End of Statement ***</b>",
            ParagraphStyle(
                "EndStatement",
                parent=styles["Normal"],
                fontSize=9,
                alignment=TA_CENTER,
                fontName="Helvetica-Bold",
            ),
        )
    )

    story.append(Spacer(1, 0.08 * inch))

    # Earned Credits display
    story.append(
        Paragraph(
            f"<b>Earned Credits : {stats.get('earned_credits', 0)}</b>",
            ParagraphStyle(
                "EarnedCredits",
                parent=styles["Normal"],
                fontSize=9,
                alignment=TA_CENTER,
                fontName="Helvetica-Bold",
            ),
        )
    )

    story.append(Spacer(1, 0.12 * inch))

    # Horizontal line
    story.append(
        Paragraph(
            "_" * 100,
            ParagraphStyle(
                "Line",
                parent=styles["Normal"],
                fontSize=8,
            ),
        )
    )

    story.append(Spacer(1, 0.08 * inch))

    # Transfer credits note
    story.append(
        Paragraph(
            "Transfer credits are not included in Earned Credits and not considered for CGPA calculation. Transfer credits + Earned Credits should meet the Total Credit requirement.",
            ParagraphStyle(
                "Footer",
                parent=styles["Normal"],
                fontSize=8,
                alignment=TA_LEFT,
                textColor=colors.HexColor("#333333"),
            ),
        )
    )

    story.append(Spacer(1, 0.08 * inch))

    # SGPA note
    story.append(
        Paragraph(
            f"Cumulative grade point average secured considering only the successfully completed courses (credits) is <b>{stats.get('sgpa', 0)}</b>",
            ParagraphStyle(
                "SGPA",
                parent=styles["Normal"],
                fontSize=9,
                alignment=TA_LEFT,
                fontName="Helvetica",
                textColor=colors.HexColor("#333333"),
            ),
        )
    )

    # Build PDF
    doc.build(story)
    buffer.seek(0)

    return buffer


def _generate_fallback_pdf(student_data):
    """
    Fallback function if reportlab is not available.
    Generates a simple text-based response.
    """
    buffer = BytesIO()

    profile = student_data.get("student_profile", {})
    stats = student_data.get("overall_stats", {})

    content = f"""INDIAN INSTITUTE OF TECHNOLOGY MADRAS

Linear Grade Card
{profile.get("first_name", "")} {profile.get("last_name", "")} ({profile.get("roll_number", "")})

============================================================================

Roll Number: {profile.get("roll_number", "")}
Student Name: {profile.get("first_name", "")} {profile.get("last_name", "")}
Department: {profile.get("department_name", "")}
Program: {profile.get("program_name", "")}

============================================================================

SGPA: {stats.get("sgpa", 0)}
Earned Credits: {stats.get("earned_credits", 0)}
Transfer Credits: {stats.get("transfer_credits", 0)}
Total Credits: {stats.get("total_credits", 0)}

============================================================================

COURSE DETAILS ({stats.get("total_courses", 0)} courses)

"""

    semesters = student_data.get("semesters", [])
    for semester in semesters:
        content += f"\n{semester.get('semester_name', '')}\n"
        content += "-" * 130 + "\n"
        content += f"{'Semester':<12} {'Course Code':<12} {'Course Name':<30} {'Category':<10} {'Credits':<8} {'Grade':<6} {'Grade Points':<12}\n"
        content += "-" * 130 + "\n"

        for course in semester.get("courses", []):
            grade = course.get("grade", "")
            grade_points = {
                "S": 10,
                "A": 9,
                "B": 8,
                "C": 7,
                "D": 6,
                "E": 5,
                "U": 0,
            }.get(grade, 0)
            credits = course.get("credits", 0) or 0
            course_name = course.get("course_name", "")[:30] or ""
            content += f"{semester.get('semester_name', ''):<12} {course.get('course_code', ''):<12} {str(course_name):<30} {course.get('category_code', '-'):<10} {str(credits):<8} {grade:<6} {str(grade_points):<12}\n"

    content += "\n\nTransfer credits are not included in Earned Credits and not considered for SGPA calculation.\nTransfer credits + Earned Credits should meet the Total Credit requirement.\n\n"
    content += f"Cumulative grade point average (SGPA) secured considering all courses including failed courses (U grade) is {stats.get('sgpa', 0)}\n"

    buffer.write(content.encode("utf-8"))
    buffer.seek(0)

    return buffer

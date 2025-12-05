"""
Views for Linear Grade Card management
"""

from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator

from grade_management.services import LinearGradeCardService
from grade_management.utils.pdf_generator import generate_grade_card_pdf
from user_management.models import Department, Program
import logging

logger = logging.getLogger(__name__)


@login_required
def search_grade_cards(request):
    """
    Search and display linear grade cards for a range of students.

    Uses LinearGradeCardService.get_student_grade_data_for_range()
    which internally uses get_enriched_student_grade_data()

    Mandatory: roll_no_from, roll_no_to
    Optional: department_code, program_id
    """
    # Get search parameters
    roll_no_from = request.GET.get("roll_no_from", "").strip()
    roll_no_to = request.GET.get("roll_no_to", "").strip()
    department_code = request.GET.get("department_code", "").strip()
    program_id = request.GET.get("program_id", "").strip()

    errors = []
    enriched_student_data = []

    # Track if search has been performed
    search_performed = any([roll_no_from, roll_no_to, department_code, program_id])

    # MANDATORY VALIDATION
    if search_performed and (not roll_no_from or not roll_no_to):
        errors.append("Both 'Roll No From' and 'Roll No To' are required")

    # Only proceed if NO validation errors
    if search_performed and not errors:
        # Get enriched grade data for student range
        enriched_student_data, range_errors = (
            LinearGradeCardService.get_student_grade_data_for_range(
                roll_no_from,
                roll_no_to,
                department_code=department_code or None,
                program_id=program_id or None,
            )
        )

        if range_errors:
            errors.extend(range_errors)

        # Update semester grade card models
        if enriched_student_data:
            updated_count, update_errors = (
                LinearGradeCardService.update_semester_grade_cards(
                    enriched_student_data
                )
            )
            if update_errors:
                # Log update errors but don't block the search
                logger.warning(f"Semester grade card update errors: {update_errors}")
            logger.info(f"Updated {updated_count} semester grade card records")

    # PAGINATION
    paginator = Paginator(enriched_student_data, 10)  # 10 students per page
    page_number = request.GET.get("page", 1)
    page_obj = paginator.get_page(page_number)

    # Filters for dropdowns
    departments = Department.all_objects.all()
    programs = Program.all_objects.all()

    context = {
        "page_obj": page_obj,
        "enriched_student_data": page_obj.object_list,
        "departments": departments,
        "programs": programs,
        "roll_no_from": roll_no_from,
        "roll_no_to": roll_no_to,
        "department_code": department_code,
        "program_id": program_id,
        "search_performed": search_performed,
        "errors": errors,
        "generated_count": len(enriched_student_data),
    }

    return render(request, "grade_management/search_grade_cards.html", context)


@login_required
def linear_grade_card_view(request, roll_number):
    """
    Display enriched linear grade card with all semesters, courses, marks, and grades.

    Uses LinearGradeCardService.get_enriched_student_grade_data()
    which internally calls get_student_details_all_semesters()

    URL: /grade-card/<roll_number>/
    """
    context = {
        "roll_number": roll_number,
    }

    try:
        # Get enriched student data
        enriched_data = LinearGradeCardService.get_enriched_student_grade_data(
            roll_number
        )

        if not enriched_data:
            context["error"] = f"No academic data found for student {roll_number}"
            return render(request, "grade_management/linear_grade_card.html", context)

        context.update(enriched_data)
        context["success"] = True

    except Exception as e:
        logger.error(f"Error loading grade card for {roll_number}: {str(e)}")
        context["error"] = f"Error loading grade card: {str(e)}"

    return render(request, "grade_management/linear_grade_card.html", context)


@login_required
def download_grade_card_pdf(request, roll_number):
    """
    Download grade card as PDF.

    Args:
        roll_number: Student's roll number

    Returns:
        PDF file as HttpResponse
    """
    try:
        # Get enriched student data
        enriched_data = LinearGradeCardService.get_enriched_student_grade_data(
            roll_number
        )

        if not enriched_data:
            return HttpResponse(
                f"No academic data found for student {roll_number}", status=404
            )

        # Generate PDF
        pdf_buffer = generate_grade_card_pdf(enriched_data)

        # Return as downloadable PDF
        response = HttpResponse(pdf_buffer, content_type="application/pdf")
        response["Content-Disposition"] = (
            f'attachment; filename="Grade_Card_{roll_number}.pdf"'
        )

        return response

    except Exception as e:
        logger.error(f"Error generating PDF for {roll_number}: {str(e)}")
        return HttpResponse(f"Error generating PDF: {str(e)}", status=500)

"""
Service to generate and manage linear grade cards for students.
Integrates with get_student_details_all_semesters to fetch enriched student data
with all semesters, courses, marks, grades, and calculated GPAs.
"""

from typing import Optional, Dict
from grade_management.utils.info_lookup import (
    get_student_details_all_semesters,
    calculate_earned_credits,
    calculate_sgpa,
    calculate_cgpa,
)
from grade_management.models import SemesterGradeCard
import logging

logger = logging.getLogger(__name__)


class LinearGradeCardService:
    """
    Service to generate and display linear grade cards for students.

    Primary method: get_enriched_student_grade_data()
    Uses get_student_details_all_semesters() to fetch complete student academic data.
    """

    @staticmethod
    def get_enriched_student_grade_data(roll_number: str) -> Optional[Dict]:
        """
        Get complete enriched student grade card data with semester-wise and overall statistics.

        This is the primary method that uses get_student_details_all_semesters()
        and calculates GPA, CGPA, and other academic metrics using refactored calculation functions.

        Args:
            roll_number: Student's roll number (username)

        Returns:
            Dict with structure:
            {
                "student_profile": {
                    "roll_number": str,
                    "first_name": str,
                    "last_name": str,
                    "department_code": str,
                    "department_name": str,
                    "program_id": str,
                    "program_name": str,
                },
                "semesters": [
                    {
                        "semester_name": str,
                        "courses": [
                            {
                                "course_code": str,
                                "course_name": str,
                                "category_code": str,
                                "category_name": str,
                                "credits": int,
                                "marks": float,
                                "grade": str,
                            },
                            ...
                        ],
                        "semester_stats": {
                            "total_courses": int,
                            "total_credits": int,
                            "sgpa": float,
                        }
                    },
                    ...
                ],
                "overall_stats": {
                    "total_semesters": int,
                    "total_courses": int,
                    "total_credits": int,
                    "earned_credits": int,
                    "cgpa": float,
                }
            }

            Returns None if student not found or error occurred.
        """
        try:
            # Fetch student data using the primary utility function
            student_data = get_student_details_all_semesters(roll_number)

            if not student_data:
                logger.warning(f"No student data found for {roll_number}")
                return None

            # Get pass/fail year information from has_student_passed
            from grade_management.utils.info_lookup import has_student_passed
            student_pass_data = has_student_passed(roll_number)
            pass_year_map = {}
            if student_pass_data and roll_number in student_pass_data:
                # Build a map of semester -> course -> year
                for semester_name, courses_dict in student_pass_data[roll_number].items():
                    if semester_name not in pass_year_map:
                        pass_year_map[semester_name] = {}
                    for course_code, pass_info in courses_dict.items():
                        pass_year_map[semester_name][course_code] = pass_info.get("pass", 0)

            # Calculate overall metrics using refactored functions
            earned_credits = calculate_earned_credits(roll_number)
            sgpa = calculate_sgpa(roll_number)
            cgpa = calculate_cgpa(roll_number)
            transfer_credits = student_data.get("transfer_credits", 0) or 0

            # Calculate semester-wise and overall statistics
            overall_stats = {
                "total_semesters": len(student_data.get("semesters", [])),
                "total_courses": 0,
                "total_credits": 0,
                "earned_credits": earned_credits,
                "transfer_credits": transfer_credits,
                "sgpa": sgpa,
                "cgpa": cgpa,
            }

            # Process each semester to calculate statistics
            for semester in student_data.get("semesters", []):
                semester_name = semester.get("semester_name", "")
                courses = semester.get("courses", [])

                semester_stats = {
                    "total_courses": len(courses),
                    "total_credits": 0,
                }

                # Calculate total credits for semester and add year info to courses
                for course in courses:
                    credits = course.get("credits", 0) or 0
                    semester_stats["total_credits"] += credits
                    overall_stats["total_credits"] += credits

                    # Add year from pass data
                    course_code = course.get("course_code", "")
                    if semester_name in pass_year_map and course_code in pass_year_map[semester_name]:
                        course["year"] = pass_year_map[semester_name][course_code]
                    else:
                        course["year"] = 0

                semester["semester_stats"] = semester_stats
                overall_stats["total_courses"] += len(courses)

            # Total Credits = Earned Credits + Transfer Credits
            overall_stats["total_credits"] += transfer_credits

            return {
                "student_profile": {
                    "roll_number": student_data.get("roll_number"),
                    "first_name": student_data.get("first_name"),
                    "last_name": student_data.get("last_name"),
                    "department_code": student_data.get("department_code"),
                    "department_name": student_data.get("department_name"),
                    "program_id": student_data.get("program_id"),
                    "program_name": student_data.get("program_name"),
                },
                "semesters": student_data.get("semesters", []),
                "overall_stats": overall_stats,
            }

        except Exception as e:
            logger.error(
                f"Error getting enriched student data for {roll_number}: {str(e)}"
            )
            return None

    @staticmethod
    @staticmethod
    def get_student_grade_data_for_range(
        roll_no_from: str,
        roll_no_to: str,
        department_code: Optional[str] = None,
        program_id: Optional[str] = None,
    ) -> tuple[list, list]:
        """
        Get enriched grade card data for a range of students using optimized bulk queries.

        Args:
            roll_no_from: Starting roll number
            roll_no_to: Ending roll number
            department_code: Optional department filter
            program_id: Optional program filter

        Returns:
            Tuple of (enriched_data_list, errors_list)
        """
        from profile_management.models import StudentMaster
        from registration_management.models import StudentCourseRegistrationDetail
        from django.db.models import Prefetch

        enriched_data_list = []
        errors = []

        try:
            # Fetch students in range with optimized queries
            students_query = StudentMaster.objects.filter(
                roll_no__username__gte=roll_no_from,
                roll_no__username__lte=roll_no_to,
            ).select_related(
                "roll_no__user_profile__department",
                "roll_no__program_id"
            )

            if not students_query.exists():
                errors.append(
                    f"No students found in range {roll_no_from} to {roll_no_to}"
                )
                return enriched_data_list, errors

            # Filter by department/program if specified
            if department_code:
                students_query = students_query.filter(
                    roll_no__user_profile__department__department_code=department_code
                )
            if program_id:
                students_query = students_query.filter(
                    roll_no__program_id=program_id
                )

            students_in_range = list(students_query)

            if not students_in_range:
                errors.append(
                    f"No students found matching filters in range {roll_no_from} to {roll_no_to}"
                )
                return enriched_data_list, errors

            # Process students in bulk
            for student in students_in_range:
                try:
                    roll_no = student.roll_no.username

                    # Get enriched data for student
                    enriched_data = (
                        LinearGradeCardService.get_enriched_student_grade_data(roll_no)
                    )

                    if enriched_data:
                        enriched_data_list.append(enriched_data)
                    else:
                        errors.append(f"Could not fetch grade data for {roll_no}")

                except Exception as e:
                    errors.append(f"Error processing {roll_no}: {str(e)}")

            logger.info(
                f"Processed {len(enriched_data_list)} students from {roll_no_from} to {roll_no_to}"
            )

        except Exception as e:
            logger.error(f"Error fetching student range: {str(e)}")
            errors.append(f"Error: {str(e)}")

        return enriched_data_list, errors

    @staticmethod
    def update_semester_grade_cards(
        enriched_student_data_list: list,
    ) -> tuple[int, list]:
        """
        Update SemesterGradeCard model records for a list of students.

        For each student, creates/updates semester-wise grade card records with:
        - GPA (Semester Grade Point Average)
        - CGPA (Cumulative Grade Point Average)
        - Earned Credits
        - Semester Order

        Args:
            enriched_student_data_list: List of enriched student data dicts

        Returns:
            Tuple of (updated_count, errors_list)
        """
        from profile_management.models import StudentMaster

        updated_count = 0
        errors = []

        try:
            for student_data in enriched_student_data_list:
                try:
                    roll_number = student_data.get("student_profile", {}).get(
                        "roll_number"
                    )
                    student_profile = student_data.get("student_profile", {})
                    semesters = student_data.get("semesters", [])

                    if not roll_number:
                        errors.append("Missing roll_number in student data")
                        continue

                    # Get student object
                    try:
                        student = StudentMaster.objects.get(
                            roll_no__username=roll_number
                        )
                    except StudentMaster.DoesNotExist:
                        errors.append(f"Student {roll_number} not found")
                        continue

                    # Get program object
                    try:
                        from user_management.models import Program

                        program = Program.objects.get(
                            id=student_profile.get("program_id")
                        )
                    except Program.DoesNotExist:
                        errors.append(f"Program not found for {roll_number}")
                        continue

                    # Get department object
                    try:
                        from user_management.models import Department

                        department = Department.objects.get(
                            department_code=student_profile.get("department_code")
                        )
                    except Department.DoesNotExist:
                        errors.append(f"Department not found for {roll_number}")
                        continue

                    # Update semester-wise records
                    for semester_order, semester_data in enumerate(semesters, start=1):
                        semester_name = semester_data.get("semester_name")
                        semester_stats = semester_data.get("semester_stats", {})

                        # Calculate CGPA up to this semester
                        cgpa_up_to_semester = (
                            LinearGradeCardService._calculate_cgpa_up_to_semester(
                                roll_number, semester_order
                            )
                        )

                        # Create or update SemesterGradeCard (semester stored as string)
                        semester_gpa = semester_stats.get("sgpa", 0.0) or 0.0
                        earned_credits = semester_stats.get("total_credits", 0)

                        semester_grade_card, created = (
                            SemesterGradeCard.objects.update_or_create(
                                student=student,
                                semester=semester_name,
                                program=program,
                                defaults={
                                    "department": department,
                                    "overall_gpa": semester_gpa,
                                    "cgpa": cgpa_up_to_semester,
                                    "earned_credits": earned_credits,
                                    "semester_order": semester_order,
                                },
                            )
                        )

                        updated_count += 1

                except Exception as e:
                    errors.append(
                        f"Error updating semester cards for {roll_number}: {str(e)}"
                    )

            logger.info(f"Updated {updated_count} semester grade card records")

        except Exception as e:
            logger.error(f"Error updating semester grade cards: {str(e)}")
            errors.append(f"Error: {str(e)}")

        return updated_count, errors

    @staticmethod
    def _calculate_cgpa_up_to_semester(roll_number: str, semester_order: int) -> float:
        """
        Calculate CGPA up to a specific semester for a student.

        Args:
            roll_number: Student roll number
            semester_order: Semester order number (1, 2, 3, ...)

        Returns:
            CGPA value up to that semester
        """
        from grade_management.models import CourseGrades
        from registration_management.models import StudentCourseRegistrationDetail

        try:
            from profile_management.models import StudentMaster

            student = StudentMaster.objects.get(roll_no__username=roll_number)

            # Get all grades for student up to this semester
            registrations = StudentCourseRegistrationDetail.objects.filter(
                student=student,
                slotbook_entry__semester__semester_sequence__lte=semester_order * 10,
            ).select_related(
                "slotbook_entry__course_number", "slotbook_entry__semester"
            )

            if not registrations.exists():
                return 0.0

            total_grade_points = 0.0
            total_credits = 0

            for reg in registrations:
                try:
                    course_grades = CourseGrades.objects.get(
                        student_course_registration=reg
                    )
                    if course_grades.grade:
                        credits = reg.slotbook_entry.course_number.total_credits or 0
                        grade_point = course_grades.grade.grade_point or 0
                        total_grade_points += grade_point * credits
                        total_credits += credits
                except CourseGrades.DoesNotExist:
                    continue

            if total_credits == 0:
                return 0.0

            cgpa = total_grade_points / total_credits
            return round(cgpa, 2)

        except Exception as e:
            logger.error(f"Error calculating CGPA for {roll_number}: {str(e)}")
            return 0.0

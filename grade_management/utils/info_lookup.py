from typing import Optional, Dict

from django.core.exceptions import ObjectDoesNotExist


def get_student_profile(roll_number: str) -> Optional[Dict]:
    """
    Given a student's roll number (username string), return basic identity and
    academic affiliation: department and program.

    Returns dict with keys:
      - roll_number, first_name, last_name
      - department_code, department_name
      - program_id, program_name

    Returns None if the student is not found.
    """
    try:
        from profile_management.models import StudentMaster, StudentAcademicDetail
    except Exception:
        return None

    try:
        student = StudentMaster.objects.select_related().get(
            roll_no__username=roll_number
        )
    except ObjectDoesNotExist:
        return None

    # Base identity
    result = {
        "roll_number": student.roll_no.username,
        "first_name": student.first_name,
        "last_name": student.last_name,
        "department_code": None,
        "department_name": None,
        "program_id": None,
        "program_name": None,
    }

    # Prefer StudentAcademicDetail which stores department/program
    try:
        acad = StudentAcademicDetail.objects.select_related(
            "department", "program"
        ).get(roll_no__username=roll_number)

        if acad.department:
            result["department_code"] = getattr(
                acad.department, "department_code", None
            )
            result["department_name"] = getattr(
                acad.department, "department_name", None
            )
        if acad.program:
            result["program_id"] = getattr(acad.program, "program_id", None)
            result["program_name"] = getattr(acad.program, "program_name", None)
        return result
    except ObjectDoesNotExist:
        # Fallback: NO RELIABLE WAY TO GET DEPARTMENT/PROGRAM FROM REGISTRATION DATA
        # StudentCourseRegistrationDetail only has course-offering department (not student's dept)
        # and does NOT have program info. So we leave them as None if StudentAcademicDetail doesn't exist.
        pass

    return result


def get_course_info(course_code: str) -> Optional[Dict]:
    """
    Given a course code (course_number), return course metadata:
      - course_code, course_name
      - category_code, category_name (from CourseMaster.ctf_course_category)
      - credits (CourseMaster.total_credits)

    Returns None if course not found.
    """
    try:
        from course_management.models.course_models import CourseMaster
    except Exception:
        return None

    try:
        course = CourseMaster.objects.select_related("ctf_course_category").get(
            course_number=course_code
        )
    except ObjectDoesNotExist:
        return None

    cat = getattr(course, "ctf_course_category", None)

    return {
        "course_code": course.course_number,
        "course_name": course.course_name,
        "category_code": getattr(cat, "category_code", None) if cat else None,
        "category_name": getattr(cat, "category_name", None) if cat else None,
        "credits": getattr(course, "total_credits", None),
    }


def get_student_details_all_semesters(roll_number: str) -> Optional[Dict]:
    """
    Get complete student profile with all semesters, courses, marks, grades, and credits.

    Uses get_student_profile() and get_course_info() internally.

    Returns dict with structure:
    {
        "roll_number": str,
        "first_name": str,
        "last_name": str,
        "department_code": str,
        "department_name": str,
        "program_id": str,
        "program_name": str,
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
                ]
            },
            ...
        ]
    }

    Returns None if student not found.
    """
    try:
        from profile_management.models import StudentMaster
        from grade_management.models import CourseGrades
    except Exception:
        return None

    # Get student profile (uses get_student_profile internally logic)
    profile = get_student_profile(roll_number)
    if profile is None:
        return None

    # Verify student exists
    try:
        student = StudentMaster.objects.get(roll_no__username=roll_number)
    except ObjectDoesNotExist:
        return None

    # Build response structure from profile
    result = {
        "roll_number": profile["roll_number"],
        "first_name": profile["first_name"],
        "last_name": profile["last_name"],
        "department_code": profile["department_code"],
        "department_name": profile["department_name"],
        "program_id": profile["program_id"],
        "program_name": profile["program_name"],
        "semesters": [],
    }

    # Get all courses with grades for this student
    try:
        course_grades = (
            CourseGrades.objects.filter(student__student=student)
            .select_related(
                "student__semester",
                "student__course_batch__slotbook_entry__course_number",
                "grade",
                "attendance_grade",
            )
            .order_by("student__semester__semester_name")
        )

        # Group by semester
        semesters_dict = {}
        for cg in course_grades:
            semester_name = cg.student.semester.semester_name
            course_code = (
                cg.student.course_batch.slotbook_entry.course_number.course_number
            )

            # Initialize semester if not exists
            if semester_name not in semesters_dict:
                semesters_dict[semester_name] = []

            # Get course info using the helper function
            course_info = get_course_info(course_code)
            if course_info:
                # Enrich with marks and grade
                course_detail = course_info.copy()
                course_detail["marks"] = cg.marks
                course_detail["grade"] = cg.grade.value_text if cg.grade else None

                semesters_dict[semester_name].append(course_detail)

        # Convert to final structure
        for semester_name in sorted(semesters_dict.keys()):
            result["semesters"].append(
                {
                    "semester_name": semester_name,
                    "courses": semesters_dict[semester_name],
                }
            )

    except Exception:
        # If error fetching grades, return profile with empty semesters
        pass

    return result


def calculate_earned_credits(roll_number: str) -> int:
    """
    Calculate total earned credits for a student including all course credits.

    Rules:
    - Earned Credits = Sum of ALL course credits (including U/Failed grades)
    - Transfer credits are tracked separately

    Args:
        roll_number: Student roll number

    Returns:
        Total earned credits across all semesters, or 0 if student not found
    """
    student_data = get_student_details_all_semesters(roll_number)
    if not student_data:
        return 0

    semesters = student_data.get("semesters", [])

    total_earned = 0

    for semester in semesters:
        courses = semester.get("courses", [])
        for course in courses:
            credits = course.get("credits", 0) or 0
            # Include ALL courses regardless of grade (including U)
            total_earned += credits

    return total_earned


def calculate_sgpa(roll_number: str) -> float:
    """
    Calculate Selective GPA (SGPA) / Cumulative GPA for a student based on program type.

    Flow:
    1. Get student data with roll_number
    2. Extract program_name from student profile
    3. Fetch grade points from ProgramGradeConfig for that program
    4. Determine eligible grades based on program type:
       - For M.S & PhD: Only S, A, B, C grades count
       - For other programs (B.Tech, etc.): Only S, A, B, C, D, E grades count
    5. Calculate: (Sum of (GradePoint × Credits) for eligible grades) / Sum of Credits for eligible grades
    6. Return SGPA rounded to 2 decimals

    Formula: (Sum of (Grade Points × Credits) for eligible grades) / Sum of Credits for eligible grades

    Rules:
    - Grade points are fetched from ProgramGradeConfig (database driven)
    - Only includes eligible grades based on program type
    - U (Fail) grade is NOT included in calculation
    - Denominator includes only credits from eligible grades
    - Transfer credits are NOT included

    Args:
        roll_number: Student roll number

    Returns:
        SGPA rounded to 2 decimal places, or 0.0 if no eligible courses or student not found
    """
    try:
        from grade_management.models import ProgramGradeConfig
    except Exception:
        return 0.0

    student_data = get_student_details_all_semesters(roll_number)
    if not student_data:
        return 0.0

    program_name = student_data.get("program_name")
    semesters = student_data.get("semesters", [])

    if not program_name:
        return 0.0

    # Determine eligible grades based on program type
    eligible_grades = ["S", "A", "B", "C", "D", "E"]
    if program_name.upper() in ["M.S", "PhD"]:
        eligible_grades = ["S", "A", "B", "C"]

    # Fetch grade points from ProgramGradeConfig for this program
    try:
        grade_configs = ProgramGradeConfig.objects.filter(
            program__program_name=program_name
        ).select_related("grade")

        # Build grade_points_map from database config
        grade_points_map = {}
        for config in grade_configs:
            if config.grade:
                grade_key = config.grade.key_text  # e.g., "S", "A", "B", etc.
                grade_points_map[grade_key] = config.grade_points

        if not grade_points_map:
            # Fallback to hardcoded if no config found
            grade_points_map = {
                "S": 10,
                "A": 9,
                "B": 8,
                "C": 7,
                "D": 6,
                "E": 5,
                "U": 0,
            }
    except Exception:
        # Fallback to hardcoded grade points if error fetching from DB
        grade_points_map = {
            "S": 10,
            "A": 9,
            "B": 8,
            "C": 7,
            "D": 6,
            "E": 5,
            "U": 0,
        }

    total_grade_points = 0
    total_credits = 0

    # Calculate using only eligible grades across all semesters
    for semester in semesters:
        courses = semester.get("courses", [])
        for course in courses:
            grade = course.get("grade", "")
            credits = course.get("credits", 0) or 0

            # Only include eligible grades in calculation
            if grade in eligible_grades and grade in grade_points_map:
                grade_point = grade_points_map[grade]
                total_grade_points += grade_point * credits
                total_credits += credits

    if total_credits == 0:
        return 0.0

    sgpa = total_grade_points / total_credits
    return round(sgpa, 2)


def calculate_cgpa(roll_number: str) -> float:
    """
    Calculate Cumulative GPA (CGPA) across all semesters using ProgramGradeConfig.

    Flow:
    1. Get student data with roll_number
    2. Extract program_name from student profile
    3. Fetch grade points from ProgramGradeConfig for that program
    4. Calculate: (Sum of GradePoint × Credits) / Sum of ALL Credits
    5. Return CGPA rounded to 2 decimals

    Formula: (Sum of all (Grade Points × Credits)) / Sum of ALL Credits

    Rules:
    - Grade points are fetched from ProgramGradeConfig (database driven)
    - Includes ALL grades (S, A, B, C, D, E, U) based on configuration
    - U (Fail) grade usually has 0 points
    - Denominator includes ALL course credits (passed and failed)
    - Transfer credits are NOT included in CGPA calculation

    Args:
        roll_number: Student roll number

    Returns:
        CGPA rounded to 2 decimal places, or 0.0 if no courses or student not found
    """
    try:
        from grade_management.models import ProgramGradeConfig
    except Exception:
        return 0.0

    student_data = get_student_details_all_semesters(roll_number)
    if not student_data:
        return 0.0

    program_name = student_data.get("program_name")
    semesters = student_data.get("semesters", [])

    if not program_name:
        return 0.0

    # Fetch grade points from ProgramGradeConfig for this program using program_name
    try:
        grade_configs = ProgramGradeConfig.objects.filter(
            program__program_name=program_name
        ).select_related("grade")

        # Build grade_points_map from database config
        grade_points_map = {}
        for config in grade_configs:
            if config.grade:
                grade_key = config.grade.key_text  # e.g., "S", "A", "B", etc.
                grade_points_map[grade_key] = config.grade_points

        if not grade_points_map:
            # Fallback to hardcoded if no config found
            grade_points_map = {
                "S": 10,
                "A": 9,
                "B": 8,
                "C": 7,
                "D": 6,
                "E": 5,
                "U": 0,
            }
    except Exception:
        # Fallback to hardcoded grade points if error fetching from DB
        grade_points_map = {
            "S": 10,
            "A": 9,
            "B": 8,
            "C": 7,
            "D": 6,
            "E": 5,
            "U": 0,
        }

    total_grade_points = 0
    total_credits = 0

    for semester in semesters:
        courses = semester.get("courses", [])
        for course in courses:
            grade = course.get("grade", "")
            credits = course.get("credits", 0) or 0

            # Include all grades in calculation if they exist in the grade points map
            if grade in grade_points_map:
                grade_point = grade_points_map[grade]
                total_grade_points += grade_point * credits
                total_credits += credits

    if total_credits == 0:
        return 0.0

    cgpa = total_grade_points / total_credits
    return round(cgpa, 2)


def has_student_passed(roll_number: str) -> Optional[Dict]:
    """
    Check if a student has passed all their courses.

    Returns nested structure:
    {
        roll_number: {
            semester_name: {
                course_code: {
                    pass: year (if passed)
                    pass: 0 (if failed)
                }
            }
        }
    }

    Args:
        roll_number: Student's roll number (username)

    Returns:
        Dict with nested structure showing course pass/fail status with year.
        Returns None if student not found.
    """
    try:
        from profile_management.models import StudentMaster
        from grade_management.models import CourseGrades, ProgramGradeConfig
    except Exception:
        return None

    try:
        StudentMaster.objects.get(roll_no__username=roll_number)
    except ObjectDoesNotExist:
        return None

    # Get student's program
    try:
        from profile_management.models import StudentAcademicDetail

        acad_detail = StudentAcademicDetail.objects.select_related("program").get(
            roll_no__username=roll_number
        )
        program = acad_detail.program
    except ObjectDoesNotExist:
        return None

    if not program:
        return None

    # Get all CourseGrades for this student through CourseBatchMember
    try:
        course_grades_list = CourseGrades.objects.filter(
            student__student__roll_no__username=roll_number,
        ).select_related(
            "student__course_batch__slotbook_entry__course_number",
            "student__course_batch__slotbook_entry__slot_book__period",
            "student__semester",
            "grade",
        )

        if not course_grades_list.exists():
            return {roll_number: {}}

        # Get passing grades from ProgramGradeConfig for this program
        passing_grades = set()
        try:
            grade_configs = ProgramGradeConfig.objects.filter(
                program=program,
                is_pass_grade=True,
            ).select_related("grade")

            for config in grade_configs:
                if config.grade and hasattr(config.grade, "key_text"):
                    passing_grades.add(config.grade.key_text)
        except Exception:
            # Fallback to default passing grades
            passing_grades = {"S", "A", "B", "C", "D", "E"}

        # Build nested structure
        result = {roll_number: {}}

        for course_grade in course_grades_list:
            semester = course_grade.student.semester
            slotbook_entry = course_grade.student.course_batch.slotbook_entry
            course = slotbook_entry.course_number
            grade = course_grade.grade.key_text if course_grade.grade else None

            # Get year from PeriodMaster through SlotBook
            period = (
                slotbook_entry.slot_book.period if slotbook_entry.slot_book else None
            )
            year = period.period_start_date.year if period else None

            # Skip if semester, course, or year is not available
            if not semester or not course or not year:
                continue

            semester_name = semester.semester_name
            course_code = course.course_number

            # Initialize semester dict if not exists
            if semester_name not in result[roll_number]:
                result[roll_number][semester_name] = {}

            # Determine pass status
            pass_status = year if (grade and grade in passing_grades) else 0

            # Add course with pass/fail status
            result[roll_number][semester_name][course_code] = {"pass": pass_status}

        return result

    except Exception:
        return None

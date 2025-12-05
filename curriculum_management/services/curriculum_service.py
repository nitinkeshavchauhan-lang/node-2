from collections import defaultdict
from django.db.models import Sum
from course_management.infrastructure import CourseRepo
from curriculum_management.infrastructure import CreditInfoRepo
from curriculum_management.infrastructure import CurriculumRepo
from profile_management.infrastructure import StudentAcademicDetailRepo
from registration_management.infrastructure import StudentCourseRegistrationDetailRepo


class CurriculumService:
    @staticmethod
    def fetch_all_batch_curriculum():
        batch_curriculums, error = CurriculumRepo.get_all_batch_curriculum()
        if error:
            return None, error
        return batch_curriculums, None

    @staticmethod
    def fetch_all_student_curricula(user):
        student_curriculums, error = (
            StudentAcademicDetailRepo.get_all_student_curricula(user)
        )
        if error:
            return None, error
        return student_curriculums, None

    @staticmethod
    def fetch_credit_info_from_curriculum_id(curriculum_id):
        curriculum, error = CurriculumRepo.get_curriculum_by_id(curriculum_id)
        if error:
            return None, error
        credit_info, error = CreditInfoRepo.get_credit_distribution_by_curriculum(
            curriculum
        )
        if error:
            return None, error
        return credit_info, error

    @staticmethod
    def fetch_semester_wise_credit_info_from_curriculum_id(curriculum_id):
        curriculum, error = CurriculumRepo.get_curriculum_by_id(curriculum_id)
        if error:
            return None, None, error
        semester_wise_credit_info, error = (
            CreditInfoRepo.get_semester_wise_credit_distribution_by_curriculum(
                curriculum
            )
        )
        category_set = set()
        semester_credit_map = defaultdict(dict)
        for entry in semester_wise_credit_info:
            category = entry.category_credit_distribution.category
            semester = entry.semester.semester_name
            recommended_credits = entry.minimum_credits_required
            mapped_baskets = getattr(entry, "mapped_baskets", [])
            mapped_courses = getattr(entry, "mapped_courses", [])

            semester_credit_map[semester].setdefault("total", 0)
            semester_credit_map[semester].setdefault("allocated_credits", 0)
            semester_credit_map[semester].setdefault("unmapped_credits", 0)
            semester_credit_map[semester].setdefault("recommendation", "")
            enriches_courses = [
                CourseRepo.get_enriched_course_mapping(mc) for mc in mapped_courses
            ]
            semester_credit_map[semester].setdefault("courses", []).extend(
                enriches_courses
            )
            semester_credit_map[semester].setdefault("baskets", []).extend(
                mapped_baskets
            )
            semester_credit_map[semester][category] = recommended_credits
            semester_credit_map[semester]["total"] += recommended_credits
            semester_credit_map[semester]["recommendation"] = entry.recommendation

            allocated_credit_sum = sum(mc.course.total_credits for mc in mapped_courses)
            semester_credit_map[semester]["allocated_credits"] += allocated_credit_sum

            category_set.add(category)

        for semester, data in semester_credit_map.items():
            data["unmapped_credits"] = max(0, data["total"] - data["allocated_credits"])

        category_list = sorted(list(category_set), key=lambda x: x.order)

        return (
            semester_wise_credit_info,
            {
                "category_list": category_list,
                "semester_credit_map": dict(semester_credit_map),
            },
            None,
        )

    @staticmethod
    def check_curriculum_compliance(student_roll_number: str):
        student_academic_detail, error = (
            StudentAcademicDetailRepo.get_student_academic_detail_by_roll_number(
                student_roll_number
            )
        )
        if error:
            return None, error
        curriculum = (
            student_academic_detail.bachelors_curricula
            or student_academic_detail.masters_curricula
            or student_academic_detail.phd_curricula
            or student_academic_detail.iddd_curricula
        )

        if not curriculum:
            return None, "No curriculum assigned to this student."

        curriculum_object = curriculum.curriculum
        expected_credit_distributions, error = (
            CreditInfoRepo.get_category_distributions_by_curriculum(curriculum_object)
        )
        if error:
            return None, "Error fetching category distributions"
        registered_courses, error = (
            StudentCourseRegistrationDetailRepo.filter_registerd_courses_by_fields(
                {"student__roll_no__username": student_roll_number}
            )
        )
        current_sem = student_academic_detail.semester
        semester_list = [f"Semester {i}" for i in range(1, int(current_sem) + 1)]
        if error:
            return None, error
        category_analysis = []
        total_required_credits = 0
        total_earned_credits = 0
        total_required_credits_upto_sem = 0
        for dist in expected_credit_distributions:
            semester_distribution, error = (
                CreditInfoRepo.get_semester_wise_credit_distribution_by_fields(
                    {
                        "category_credit_distribution": dist,
                        "semester__semester_name__in": semester_list,
                    }
                )
            )
            if error:
                return None, error

            required = dist.minimum_credits_required
            required_credits_upto_sem = sum(
                [
                    semester_dist.minimum_credits_required
                    for semester_dist in semester_distribution
                ]
            )
            earned = (
                registered_courses.filter(category=dist.category).aggregate(
                    total=Sum("slotbook_entry__course_number__total_credits")
                )["total"]
                or 0
            )
            total_required_credits += required
            total_earned_credits += earned
            total_required_credits_upto_sem += required_credits_upto_sem
            category_analysis.append(
                {
                    "category": dist.category,
                    "required_credits": required,
                    "required_credits_upto_sem": required_credits_upto_sem,
                    "earned_credits": earned,
                }
            )
        registered_courses_map = defaultdict(set)

        for registered_course in registered_courses:
            semester_name = registered_course.semester.semester_name
            course_code = registered_course.slotbook_entry.course_number.course_number
            if semester_name and course_code:
                registered_courses_map[semester_name].add(course_code)
        semester_analysis_qs = (
            registered_courses.values("semester__semester_name")
            .annotate(total_credits=Sum("slotbook_entry__course_number__total_credits"))
            .order_by("semester__semester_sequence")
        )
        category_wise_credits_qs = registered_courses.values(
            "semester__semester_name", "category__category_name"
        ).annotate(total=Sum("slotbook_entry__course_number__total_credits"))
        credits_map = defaultdict(dict)
        for item in category_wise_credits_qs:
            credits_map[item["semester__semester_name"]][
                item["category__category_name"]
            ] = item["total"] or 0

        semester_analysis = []
        for sem_data in semester_analysis_qs:
            sem_name = sem_data["semester__semester_name"]
            semester_analysis.append(
                {
                    "semester": sem_name,
                    "total_credits": sem_data["total_credits"],
                    "category_wise_credits": credits_map.get(sem_name, {}),
                }
            )
        compliance = {
            "roll_number": student_academic_detail.roll_no.username,
            "program": student_academic_detail.program.program_id,
            "department": student_academic_detail.department.department_code,
            "branch": student_academic_detail.branch.branch_code,
            "curriculum": curriculum_object,
            "total_required_credits": total_required_credits,
            "total_earned_credits": total_earned_credits,
            "total_required_credits_upto_sem": total_required_credits_upto_sem,
            "category_analysis": category_analysis,
            "semester_analysis": semester_analysis,
            "registered_course_map": registered_courses_map,
            "current_semester": f"Semester {str(current_sem)}",
        }

        return compliance, None

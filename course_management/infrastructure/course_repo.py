from course_management.models import CourseMaster


class CourseRepo:
    @staticmethod
    def get_requisites_for_course(course: CourseMaster):
        return {
            "hard_prerequisites": course.course_hard_prerequisite
            if course.course_hard_prerequisite
            else [],
            "soft_prerequisites": course.course_soft_prerequisite
            if course.course_soft_prerequisite
            else [],
            "corequisites": course.course_corequisite
            if course.course_corequisite
            else [],
            "equivalence": course.course_equivalence
            if course.course_equivalence
            else [],
        }

    @staticmethod
    def get_enriched_course_mapping(mapping):
        course = mapping.course
        requisites = CourseRepo.get_requisites_for_course(course)

        return {"mapping": mapping, "course": course, **requisites}

from course_management.models import CourseSemesterMapping


class CourseMappingRepo:
    @staticmethod
    def get_all_course_mapping_from_semester_category(semester_category_map):
        try:
            mapped_courses = CourseSemesterMapping.objects.filter(
                semester=semester_category_map
            )
            return mapped_courses, None
        except Exception as e:
            return None, str(e)

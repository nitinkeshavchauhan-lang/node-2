from django.template.defaulttags import register


@register.filter(name="get_item")
def get_item(dictionary, key):
    return dictionary.get(key)


@register.filter
def get_category_object_item(overall_credit_info, category):
    for item in overall_credit_info:
        if item.category.category_name == category.category_name:
            return item.minimum_credits_required
    return 0


@register.filter
def get_category_credits_from_compliance(compliance, category):
    for category_analysis_item in compliance["category_analysis"]:
        if category_analysis_item["category"] == category:
            return category_analysis_item["earned_credits"]
    return 0


@register.filter
def get_semester_credits_from_compliance(compliance, semester):
    for semester_object in compliance["semester_analysis"]:
        if semester == semester_object["semester"]:
            return semester_object["total_credits"]
    return 0


@register.simple_tag
def get_semester_category_credits_from_compliance(compliance, semester, category):
    semester_analysis = compliance.get("semester_analysis", [])
    for sem in semester_analysis:
        sem_name = sem.get("semester__semester_name") or sem.get("semester")
        if sem_name == semester:
            category_map = sem.get("category_wise_credits", {})
            return category_map.get(category.category_name, 0)

    return 0


@register.simple_tag
def get_course_compliance(compliance, semester, course_number):
    """
    Returns True if the course_number exists in the registered courses for the given semester.
    """
    registered_map = compliance.get("registered_course_map", {})
    registered_courses = registered_map.get(semester, [])
    return course_number in registered_courses


@register.simple_tag
def get_courses_in_basket(basket):
    """
    Returns all courses inside a basket as a string separated by ' / '.
    Format: CODE - NAME / ...
    """
    if not basket:
        return ""

    courses = basket.courses.all()

    return " / ".join(
        f"{course.course_number} - {course.course_name}" for course in courses
    )


@register.filter(name="flatten_requisites")
def flatten_requisites(prerequisite_groups):
    if not prerequisite_groups:
        return "None"

    group_expressions = []

    group = prerequisite_groups
    expressions = []

    for course_link in group.courses.all():
        expressions.append(course_link.requisite_course.course_number)

    for subgroup in group.subgroups.all():
        sub_expr = []
        for course_link in subgroup.courses.all():
            sub_expr.append(course_link.requisite_course.course_number)
        if sub_expr:
            sub_joined = f" {subgroup.requisite_type} ".join(sub_expr)
            if len(sub_expr) > 1:
                sub_joined = f"({sub_joined})"
            expressions.append(sub_joined)

    if expressions:
        joined_expr = f" {group.requisite_type} ".join(expressions)
        if len(expressions) > 1:
            joined_expr = f"({joined_expr})"
        group_expressions.append(joined_expr)

    return " OR ".join(group_expressions)


@register.filter(name="flatten_equivalence")
def flatten_equivalence(equivalence_groups):
    if not equivalence_groups:
        return "None"

    group_expressions = []

    expressions = []
    group = equivalence_groups
    for course_link in group.courses.all():
        expressions.append(course_link.equivalence_course.course_number)

    for subgroup in group.subgroups.all():
        sub_expr = []
        for course_link in subgroup.courses.all():
            sub_expr.append(course_link.equivalence_course.course_number)
        if sub_expr:
            sub_joined = f" {subgroup.equivalence_type} ".join(sub_expr)
            if len(sub_expr) > 1:
                sub_joined = f"({sub_joined})"
            expressions.append(sub_joined)

    if expressions:
        joined_expr = f" {group.equivalence_type} ".join(expressions)
        if len(expressions) > 1:
            joined_expr = f"({joined_expr})"
        group_expressions.append(joined_expr)

    return " OR ".join(group_expressions)

from business_rules import actions
from business_rules import variables
from business_rules.variables import BaseVariables

from batch_management.models import Batch
from user_management.models import Program


class RegistrationVariables(BaseVariables):
    def __init__(self, student, course):
        self.student = student
        self.course = course

    @variables.select_multiple_rule_variable(
        label="Batch",
        options=lambda: Batch.objects.all().values_list("batch_name", flat=True),
    )
    def batch(self):
        name = getattr(getattr(self.student, "batch", None), "batch_name", None)
        return [name] if name is not None else []

    @variables.select_multiple_rule_variable(
        label="Program",
        options=lambda: Program.objects.all().values_list("program_name", flat=True),
    )
    def program(self):
        name = getattr(getattr(self.student, "program", None), "program_name", None)
        return [name] if name is not None else []

    @variables.boolean_rule_variable(label="Has Hard Prerequisite Group")
    def has_hard_prereq_group(self):
        return self.course.course_hard_prerequisite is not None

    @variables.boolean_rule_variable(label="Has Soft Prerequisite Group")
    def has_soft_prereq_group(self):
        return self.course.course_soft_prerequisite is not None

    @variables.boolean_rule_variable(label="Has Co-requisite Group")
    def has_coreq_group(self):
        return self.course.course_corequisite is not None

    def _build_student_ctx(self):
        return {
            "id": self.student.id,
            "batch": getattr(self.student, "batch", None),
            "program": getattr(self.student, "program", None),
        }


class RegistrationActions(actions.BaseActions):
    def __init__(self, context):
        """
        context can be a dict or object that you pass in from the
        registration flow to collect enforcement results.
        """
        self.context = context

    @actions.rule_action(label="Enforce Hard Prerequisites")
    def enforce_hard_prerequisites(self):
        self.context.setdefault("enforcements", []).append("HARD_PREREQ")

    @actions.rule_action(label="Enforce Soft Prerequisites")
    def enforce_soft_prerequisites(self):
        self.context.setdefault("enforcements", []).append("SOFT_PREREQ")

    @actions.rule_action(label="Block Registration")
    def block_registration(self):
        self.context.setdefault("blocked", True)

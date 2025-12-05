from registration_management.infrastructure import (
    CourseBatchCreationRepo,
    StudentCourseRegistrationDetailRepo,
)
from slotbook_management.infrastructure import SlotBookEntryRepo


class CourseBatchCreationService:
    @staticmethod
    def _construct_create_payload(data):
        period = data.get("period")
        slot = data.get("slot")
        faculty = data.get("faculty")
        course = data.get("course")
        number_of_batches = data.get("number_of_batches")
        students_per_batch = data.get("students_per_batch")
        slotbook_filters = {
            "slot_book__period": period,
            "slot": slot,
            "faculty": faculty,
            "course_number": course,
        }
        slotbook_entries, error = SlotBookEntryRepo.filter_slotbook_entry_by_fields(
            slotbook_filters
        )
        if error:
            return None, error
        if not slotbook_entries.exists():
            return None, "No slotbook entry found"
        slotbook_entry = slotbook_entries.first()
        registration_filters = {"slotbook_entry": slotbook_entry}
        registrations, error = (
            StudentCourseRegistrationDetailRepo.filter_registerd_courses_by_fields(
                registration_filters
            )
        )
        if error:
            return None, error
        total_registration = registrations.count()
        if number_of_batches * students_per_batch < total_registration:
            return (
                None,
                "Number of batches and students per batch is less than total registration",
            )

        create_payload = {
            "slotbook_entry": slotbook_entry,
            "number_of_batches": number_of_batches,
            "students_per_batch": students_per_batch,
            "created_by": data.get("created_by"),
        }
        return create_payload, None

    @staticmethod
    def _construct_update_payload(data):
        updated_field = {
            "number_of_batches": data.get("number_of_batches"),
            "students_per_batch": data.get("students_per_batch"),
        }
        return updated_field, None

    @staticmethod
    def create_course_batch_creation(data):
        cleaned_data, error = CourseBatchCreationService._construct_create_payload(data)
        if error:
            return None, error
        filters = {
            "slotbook_entry": cleaned_data.get("slotbook_entry"),
            "created_by": cleaned_data.get("created_by"),
        }
        course_batch_creation_request, error = (
            CourseBatchCreationRepo.filter_course_batch_creation_request_by_fields(
                filters
            )
        )

        update_payload, error = CourseBatchCreationService._construct_update_payload(
            data
        )
        if error:
            return None, error
        defaults = {**cleaned_data, **update_payload}
        course_batch_creation_request, error = (
            CourseBatchCreationRepo.update_or_create_batch_creation_request(
                defaults, filters
            )
        )
        if error:
            return None, error
        return course_batch_creation_request, None

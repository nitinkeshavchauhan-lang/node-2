from collections import defaultdict
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from slotbook_management.models import SlotBookEntry
from registration_management.models import (
    CourseBatchCreationRequest,
    CourseBatch,
    StudentCourseRegistrationDetail,
    CourseBatchMember,
)
from django.db import transaction


@receiver(post_save, sender=SlotBookEntry)
def create_default_course_batch(sender, instance, created, *args, **kwargs):
    _ = sender
    if created:
        created_by = User.objects.filter(is_superuser=True).first()
        _, _ = CourseBatchCreationRequest.objects.get_or_create(
            slotbook_entry=instance,
            created_by=created_by,
            number_of_batches=1,
            students_per_batch=None,
        )

        if not CourseBatch.objects.filter(slotbook_entry=instance):
            CourseBatch.objects.create(
                slotbook_entry=instance,
                classroom=instance.classroom,
                slot=instance.slot,
                faculty=instance.faculty,
                batch_name=f"{instance.course_number.course_number} - {instance.slot.slot_name} - Batch 1",
                batch_number=1,
            )


def ensure_default_batch(slotbook_entry, batch_creation_request):
    if not CourseBatch.objects.filter(slotbook_entry=slotbook_entry).exists():
        try:
            with transaction.atomic():
                default_course_batch = CourseBatch.objects.create(
                    slotbook_entry=slotbook_entry,
                    batch_creation_request=batch_creation_request,
                    batch_name=f"{slotbook_entry.course_number.course_number} - {slotbook_entry.slot.slot_name} - Batch 1",
                    batch_number=1,
                )
                default_course_batch.faculty = slotbook_entry.faculty
                default_course_batch.classroom = slotbook_entry.classroom
                default_course_batch.slot = slotbook_entry.slot
                default_course_batch.save()
                registered_students = StudentCourseRegistrationDetail.objects.filter(
                    slotbook_entry=slotbook_entry
                )
                if registered_students:
                    CourseBatchMember.objects.bulk_create(
                        [
                            CourseBatchMember(
                                course_batch=default_course_batch,
                                student=student_registration_detail.student,
                                semester=student_registration_detail.semester,
                            )
                            for student_registration_detail in registered_students
                        ]
                    )
        except Exception as e:
            raise e


@receiver(post_save, sender=CourseBatchCreationRequest)
def create_course_batches(sender, instance, created, *args, **kwargs):
    _ = sender
    slotbook_entry = instance.slotbook_entry
    if created:
        ensure_default_batch(slotbook_entry, instance)
        return
    total_batches = instance.number_of_batches or 1
    existing_batches = CourseBatch.objects.filter(slotbook_entry=slotbook_entry)
    existing_count = existing_batches.count()

    students_per_batch = instance.students_per_batch
    if total_batches > existing_count:
        to_create = total_batches - existing_count
        last_batch_number = existing_count

        new_batches = [
            CourseBatch(
                slotbook_entry=instance.slotbook_entry,
                slot=instance.slotbook_entry.slot,
                batch_creation_request=instance,
                batch_name=f"{instance.slotbook_entry.course_number.course_number} - {instance.slotbook_entry.slot.slot_name} - Batch {i + last_batch_number + 1}",
                batch_number=i + last_batch_number + 1,
            )
            for i in range(to_create)
        ]
        with transaction.atomic():
            CourseBatch.objects.bulk_create(new_batches)

        all_batches = CourseBatch.objects.filter(
            slotbook_entry=instance.slotbook_entry
        ).order_by("batch_number")
        all_students = list(
            StudentCourseRegistrationDetail.objects.filter(
                slotbook_entry=slotbook_entry
            )
        )
        if not all_students:
            return

        CourseBatchMember.objects.filter(
            course_batch__slotbook_entry=instance.slotbook_entry
        ).delete()

        total_students = len(all_students)
        if not students_per_batch:
            students_per_batch = (total_students + total_batches - 1) // total_batches
        registration_qs = StudentCourseRegistrationDetail.objects.filter(
            slotbook_entry=slotbook_entry
        ).select_related("student")
        reg_by_student = defaultdict(list)
        for reg in registration_qs:
            reg_by_student[reg.student].append(reg.semester)
        with transaction.atomic():
            index = 0
            members_to_create = []

            for batch in all_batches:
                batch_students = all_students[index : index + students_per_batch]
                if not batch_students:
                    break
                for reg in batch_students:
                    semesters = reg_by_student.get(reg.student, [])
                    for semester in semesters:
                        members_to_create.append(
                            CourseBatchMember(
                                course_batch=batch,
                                student=reg.student,
                                semester=semester,
                            )
                        )

                index += students_per_batch

            CourseBatchMember.objects.bulk_create(
                members_to_create, ignore_conflicts=True
            )

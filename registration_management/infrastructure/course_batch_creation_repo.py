from registration_management.models import CourseBatchCreationRequest


class CourseBatchCreationRepo:
    @staticmethod
    def create_course_batch_creation(data):
        try:
            course_batch_creation = CourseBatchCreationRequest.objects.create(**data)
            return course_batch_creation, None
        except Exception as e:
            return None, str(e)

    @staticmethod
    def filter_course_batch_creation_request_by_fields(filter):
        try:
            course_batch_creation = CourseBatchCreationRequest.objects.filter(**filter)
            return course_batch_creation, None
        except Exception as e:
            return None, str(e)

    @staticmethod
    def update_course_batch_creation_request(id, data):
        try:
            course_batch_creation = CourseBatchCreationRequest.objects.get(id=id)
            for key, value in data.items():
                setattr(course_batch_creation, key, value)
            course_batch_creation.save()
            return course_batch_creation, None
        except Exception as e:
            return None, str(e)

    @staticmethod
    def update_or_create_batch_creation_request(defaults, filters):
        try:
            course_batch_creation = CourseBatchCreationRequest.objects.update_or_create(
                defaults=defaults, **filters
            )
            return course_batch_creation, None
        except Exception as e:
            return None, str(e)

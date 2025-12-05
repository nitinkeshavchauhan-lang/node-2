from batch_management.models import BatchCurriculum
from curriculum_management.models import Curriculum


class CurriculumRepo:
    @staticmethod
    def get_all_batch_curriculum():
        try:
            return BatchCurriculum.objects.all(), None
        except Exception as e:
            return None, str(e)

    @staticmethod
    def get_curriculum_by_id(curriculum_id):
        try:
            return Curriculum.objects.get(id=curriculum_id), None
        except Exception as e:
            return None, str(e)

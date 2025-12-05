from enum import Enum


class CoreResponseMessage(Enum):
    ERROR_PROCESSING_REQUEST = "Error processing request"


STATUS_CHOICES = [
    (0, "Inactive"),
    (1, "Active"),
]

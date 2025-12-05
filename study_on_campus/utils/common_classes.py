import uuid
from typing import Any

from django.db import models
from import_export import resources
from xid import XID

from study_on_campus.utils.common_functions import xid_to_uuid

from .common_constants import STATUS_CHOICES


class BaseModel(models.Model):
    """
    An abstract base model that provides soft delete functionality and timestamp fields.

    This model adds the following features to all inheriting models:
    - Unique UUID-based primary key using XID.
    - Automatic `created_at` and `modified_at` timestamps.
    - Soft delete mechanism using `is_deleted` and `deleted_at`.

    Attributes:
        id (UUIDField): A unique identifier for the model instance.
        created_at (DateTimeField): Timestamp when the record was created.
        modified_at (DateTimeField): Timestamp when the record was last updated.
        deleted_at (DateTimeField): Timestamp when the record was soft deleted; null if not deleted.
        is_deleted (BooleanField): Flag indicating whether the record is considered deleted.
    """

    id = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False, unique=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)
    status = models.PositiveIntegerField(choices=STATUS_CHOICES, default=1)

    def save(self, *args, **kwargs):
        """
        Override the default save method to assign a custom UUID using XID
        if the object does not already have an ID.
        """
        if not self.id:
            self.id = xid_to_uuid(XID().string())
        super().save(*args, **kwargs)

    def delete(self, using=None, keep_parents=False):
        """
        Perform a soft delete on the object.

        Instead of permanently removing the record from the database,
        this method marks it as deleted by setting `is_deleted` to True and
        populating `deleted_at` with the current timestamp.

        Args:
            using (str, optional): The database alias to use.
            keep_parents (bool, optional): Whether to keep parent model data when using multi-table inheritance.
        """
        self.status = 0
        self.save()

    def restore(self):
        """
        Restore a soft-deleted object.

        This method reverses a soft delete by clearing `is_deleted` and `deleted_at`,
        making the object active again.
        """
        self.status = 1
        self.save()

    class Meta:
        abstract = True


class TestCase:
    """
    A class to represent a test case for a testing framework.

    Attributes:
        name (str): The name of the test case.
        test_type (str): The type of the test (e.g., 'unit', 'integration').
        mock_data (Any): Mock data to be used in the test.
        expected_result (Any): The expected result of the test.

        assert_test (bool): Whether the test should pass or fail.
        args (Optional[Any]): Additional arguments for the test, default is None.
    """

    __test__ = False

    def __init__(
        self,
        name: str,
        test_type: str,
        mock_data: Any,
        expected_result: Any,
        assert_test: bool,
        args: Any | None = None,
    ):
        """
        Initializes a TestCase instance.

        Parameters:
            name (str): The name of the test case.
            test_type (str): The type of the test (e.g., 'unit', 'integration').
            mock_data (Any): Mock data to be used in the test.
            expected_result (Any): The expected result of the test.
            assert_test (bool): Indicates whether the test should pass (True) or fail (False).
            args (Optional[Any], optional): Additional arguments for the test, by default None.
        """
        self.name = name
        self.test_type = test_type
        self.mock_data = mock_data
        self.expected_result = expected_result
        self.assert_test = assert_test
        self.args = args


class BaseImportExportResource(resources.ModelResource):
    """
    Base resource class for django-import-export that standardizes import behavior
    for all models inheriting from BaseModel.

    This class excludes system-managed fields from being imported:
        - 'id': UUID primary key auto-generated using XID; should not be user-provided.
        - 'created_at': Auto timestamp for record creation.
        - 'modified_at': Auto timestamp for last modification.
        - 'status': Internal status field used for soft deletion logic.

    Use this class as a parent for model-specific import-export resources to
    ensure consistent and clean import behavior across the project.
    """

    def get_import_fields(self):
        """
        Override the default import fields to exclude system-managed fields.

        Returns:
            list: A filtered list of import fields excluding 'id', 'created_at',
                  'modified_at', and 'status'.
        """
        fields = super().get_import_fields()
        return [
            f
            for f in fields
            if f.attribute not in ["id", "created_at", "modified_at", "status"]
        ]

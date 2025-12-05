from django.db.models.signals import post_delete
from django.db.models.signals import post_save
from django.db.models.signals import pre_save
from django.dispatch import receiver

from user_management.models import DepartmentMember


@receiver(post_save, sender=DepartmentMember)
def add_user_to_group(sender, instance, created, **kwargs):
    """
    Signal handler to add a user to the appropriate auth group after a
    DepartmentMember instance is saved.

    Args:
        sender (Model): The model class (DepartmentMember).
        instance (DepartmentMember): The actual instance being saved.
        created (bool): Whether this is a new instance.
        kwargs (dict): Additional keyword arguments.
    """
    _ = sender
    _ = created
    user = instance.member
    new_group = instance.membership_type.membership_type_auth_group
    if not user.groups.filter(id=new_group.id).exists():
        user.groups.add(new_group)


@receiver(pre_save, sender=DepartmentMember)
def remove_user_from_old_group(sender, instance, **kwargs):
    """
    Signal handler to remove a user from their previous auth group before
    updating a DepartmentMember instance.

    Args:
        sender (Model): The model class (DepartmentMember).
        instance (DepartmentMember): The instance being saved.
        kwargs (dict): Additional keyword arguments.
    """
    _ = sender
    if not instance.pk:
        return None
    try:
        old_instance = DepartmentMember.objects.get(pk=instance.pk)
    except Exception as e:
        return str(e)
    if old_instance.membership_type != instance.membership_type:
        old_group = old_instance.membership_type.membership_type_auth_group
        instance.member.groups.remove(old_group)


@receiver(post_delete, sender=DepartmentMember)
def remove_user_from_group(sender, instance, **kwargs):
    """
    Signal handler to remove a user from their auth group after a
    DepartmentMember instance is deleted.

    Args:
        sender (Model): The model class (DepartmentMember).
        instance (DepartmentMember): The instance being deleted.
        kwargs (dict): Additional keyword arguments.
    """
    _ = sender
    old_group = instance.membership_type.membership_type_auth_group
    instance.member.groups.remove(old_group)

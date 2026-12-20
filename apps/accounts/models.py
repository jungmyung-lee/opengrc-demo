from django.contrib.auth.models import AbstractUser
from django.db import models


class Organization(models.Model):
    """A tenant. Every audit record belongs (directly or indirectly) to one organization."""

    name = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(unique=True)

    def __str__(self) -> str:
        return self.name


class Role(models.TextChoices):
    ADMIN = "admin", "Admin"
    PROJECT_MANAGER = "project_manager", "Project Manager"
    AUDITOR = "auditor", "Auditor"
    VIEWER = "viewer", "Viewer"
    BUSINESS_USER = "business_user", "Business User"


class User(AbstractUser):
    """One user belongs to one organization and has one role.

    organization is empty only for superusers (platform operators), who are not tenants.
    PROTECT: deleting an organization must never silently delete its users.
    """

    organization = models.ForeignKey(
        Organization,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="users",
    )
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.VIEWER)

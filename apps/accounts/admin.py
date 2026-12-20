from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Organization, User


@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(User)
class AccountUserAdmin(UserAdmin):
    list_display = ("username", "organization", "role", "is_staff")
    list_filter = ("organization", "role")
    fieldsets = UserAdmin.fieldsets + (("Audit access", {"fields": ("organization", "role")}),)
    add_fieldsets = UserAdmin.add_fieldsets + (("Audit access", {"fields": ("organization", "role")}),)

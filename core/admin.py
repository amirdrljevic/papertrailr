# core/admin.py
from django.contrib import admin
from .models import Department, Workspace

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name", "code", "workspace", "manager", "parent", "is_active", "created_at")
    search_fields = ("name", "code", "description")
    list_filter = ("is_active", "workspace")
    autocomplete_fields = ("manager", "parent", "workspace")
    ordering = ("name",)

@admin.register(Workspace)
class WorkspaceAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "timezone", "locale", "is_active", "created_at")
    search_fields = ("name", "slug")
    list_filter = ("is_active",)
    prepopulated_fields = {"slug": ("name",)}

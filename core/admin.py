# core/admin.py
from django.contrib import admin
from .models import Department

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name", "code", "manager", "parent", "is_active", "created_at")
    search_fields = ("name", "code", "description")
    list_filter = ("is_active",)
    autocomplete_fields = ("manager", "parent")
    ordering = ("name",)

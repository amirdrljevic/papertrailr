# core/models.py
from django.db import models
from django.conf import settings

class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        unique=True,        # unique when provided; allows multiple NULLs
        help_text="Short ID like HR, IT, FIN"
    )
    description = models.TextField(blank=True)

    manager = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name="managed_departments",
        help_text="Optional department manager"
    )

    parent = models.ForeignKey(
        "self",
        null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name="subdepartments",
        help_text="Optional parent department for hierarchy"
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)  # set once
    updated_at = models.DateTimeField(auto_now=True)      # update on save

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Company(models.Model):
    name = models.CharField(
        max_length=150,
        unique=True,
        help_text="Company display name"
    )
    slug = models.SlugField(
        max_length=100,
        unique=True,
        help_text="URL-friendly identifier, e.g., acme"
    )
    timezone = models.CharField(
        max_length=64,
        default="UTC",
        help_text="IANA timezone, e.g., Europe/Sarajevo"
    )
    locale = models.CharField(
        max_length=10,
        default="en-US",
        help_text="BCP 47 language tag, e.g., bs-BA"
    )
    is_active = models.BooleanField(default=True)
    settings = models.JSONField(
        default=dict,
        blank=True,
        help_text="Arbitrary settings/feature flags"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name
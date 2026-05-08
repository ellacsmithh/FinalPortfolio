from django.contrib import admin

from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "summary")
    search_fields = ("title", "summary", "description", "category")
    list_filter = ("category",)

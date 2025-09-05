from django.contrib import admin

from manager_app.models import Tag, Task


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    search_fields = ("name", )
    list_display = ("name", )


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    search_fields = ("content", )
    list_display = ("content", "created_datetime", )
    list_filter = ("tags", )

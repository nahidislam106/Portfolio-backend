from django.contrib import admin
from .models import PersonalData, Experience, Education, Skill, Project, Blog, ContactMessage


@admin.register(PersonalData)
class PersonalDataAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'designation', 'updated_at']
    search_fields = ['name', 'email']


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['title', 'company', 'duration', 'order']
    list_editable = ['order']
    search_fields = ['title', 'company']
    ordering = ['order']


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ['title', 'institution', 'duration', 'order']
    list_editable = ['order']
    search_fields = ['title', 'institution']
    ordering = ['order']


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'order']
    list_editable = ['order']
    search_fields = ['name']
    ordering = ['order']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'role', 'order', 'created_at']
    list_editable = ['order']
    search_fields = ['name', 'description']
    ordering = ['order']
    list_filter = ['role']


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ['title', 'published_at', 'reading_time_minutes']
    search_fields = ['title', 'description']
    list_filter = ['published_at']
    ordering = ['-published_at']


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'created_at', 'is_read']
    list_filter = ['is_read', 'created_at']
    search_fields = ['name', 'email', 'message']
    readonly_fields = ['name', 'email', 'message', 'created_at']
    list_editable = ['is_read']
    ordering = ['-created_at']

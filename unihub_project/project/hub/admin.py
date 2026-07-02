from django.contrib import admin
from .models import University, Department, Course, Document

@admin.register(University)
class UniversityAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'acronym')
    search_fields = ('name', 'acronym')

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'university')
    list_filter = ('university',)
    search_fields = ('name',)

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    # Διορθώθηκε με τα πραγματικά πεδία του μοντέλου: code, name, year, semester, is_core, category
    list_display = ('id', 'code', 'name', 'semester', 'is_core', 'category')
    list_filter = ('semester', 'is_core', 'category', 'department')
    search_fields = ('name', 'code')

@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'doc_type', 'course', 'upload_date')
    list_filter = ('doc_type', 'course__department')
    search_fields = ('title',)
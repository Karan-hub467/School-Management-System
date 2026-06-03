from django.contrib import admin
from .models import ClassGrade, Section, Subject, Exam, ExamResult, Timetable


@admin.register(ClassGrade)
class ClassGradeAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'order')
    search_fields = ('name', 'code')
    ordering = ['order']


@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ('name', 'class_grade', 'code')
    list_filter = ('class_grade',)
    search_fields = ('name', 'code')


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'subject_type', 'is_lab', 'max_marks', 'pass_marks')
    list_filter = ('subject_type', 'is_lab')
    search_fields = ('name', 'code')
    filter_horizontal = ('classes',)


class ExamResultInline(admin.TabularInline):
    model = ExamResult
    extra = 1
    autocomplete_fields = ('student', 'subject')


@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ('name', 'class_grade', 'term', 'academic_year', 'start_date', 'end_date', 'is_published')
    list_filter = ('is_published', 'term', 'academic_year', 'class_grade')
    search_fields = ('name', 'class_grade__name')
    inlines = [ExamResultInline]


@admin.register(ExamResult)
class ExamResultAdmin(admin.ModelAdmin):
    list_display = ('student', 'exam', 'subject', 'marks_obtained', 'grade')
    list_filter = ('exam', 'grade', 'subject')
    search_fields = ('student__admission_number', 'student__user__first_name', 'student__user__last_name')


@admin.register(Timetable)
class TimetableAdmin(admin.ModelAdmin):
    list_display = ('class_grade', 'subject', 'teacher', 'day_of_week', 'start_time', 'end_time', 'is_active')
    list_filter = ('day_of_week', 'class_grade', 'is_active')
    search_fields = ('class_grade__name', 'subject__name', 'teacher__username')

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView, ListView
from django.db.models import Q, Sum, Avg, Count
from django.db.models.functions import TruncMonth
from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from django.template.loader import render_to_string
from datetime import datetime, timedelta
from io import BytesIO

from apps.students.models import Student
from apps.academics.models import ExamResult, Exam
from apps.attendance.models import Attendance
from apps.finance.models import FeePayment
from apps.academics.models import ClassGrade


class ReportDashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'reports/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['classes'] = ClassGrade.objects.all()
        context['years'] = ['2024', '2025', '2026']
        return context


class AttendanceReportView(LoginRequiredMixin, TemplateView):
    template_name = 'reports/attendance_report.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        class_id = self.request.GET.get('class', '')
        month = self.request.GET.get('month', datetime.now().month)
        year = self.request.GET.get('year', datetime.now().year)

        students = Student.objects.filter(is_active=True)
        if class_id:
            students = students.filter(class_grade_id=class_id)

        report_data = []
        for student in students:
            attendance = Attendance.objects.filter(
                student=student,
                date__month=month,
                date__year=year
            )
            total = attendance.count()
            present = attendance.filter(status='present').count()
            absent = attendance.filter(status='absent').count()
            late = attendance.filter(status='late').count()

            report_data.append({
                'student': student,
                'total': total,
                'present': present,
                'absent': absent,
                'late': late,
                'percentage': (present / total * 100) if total > 0 else 0,
            })

        context['report_data'] = report_data
        context['selected_class'] = class_id
        context['selected_month'] = month
        context['selected_year'] = year
        context['classes'] = ClassGrade.objects.all()
        context['months'] = range(1, 13)
        context['years'] = ['2024', '2025', '2026']
        return context


class AcademicReportView(LoginRequiredMixin, TemplateView):
    template_name = 'reports/academic_report.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        exam_id = self.request.GET.get('exam', '')
        class_id = self.request.GET.get('class', '')

        exams = Exam.objects.filter(is_published=True)
        if class_id:
            exams = exams.filter(class_grade_id=class_id)
            context['students'] = Student.objects.filter(
                class_grade_id=class_id, is_active=True
            )

        if exam_id:
            exam = get_object_or_404(Exam, id=exam_id)
            results = ExamResult.objects.filter(exam=exam).select_related(
                'student__user', 'subject'
            )
            students_data = {}
            for result in results:
                sid = result.student_id
                if sid not in students_data:
                    students_data[sid] = {
                        'student': result.student,
                        'results': [],
                        'total_marks': 0,
                        'total_subjects': 0,
                    }
                students_data[sid]['results'].append(result)
                students_data[sid]['total_marks'] += float(result.marks_obtained)
                students_data[sid]['total_subjects'] += 1

            for sid, data in students_data.items():
                total_possible = sum(
                    r.subject.max_marks for r in data['results']
                )
                data['percentage'] = (
                    data['total_marks'] / total_possible * 100
                ) if total_possible > 0 else 0

            context['exam'] = exam
            context['students_data'] = students_data.values()

        context['exams'] = exams
        context['classes'] = ClassGrade.objects.all()
        context['selected_exam'] = exam_id
        context['selected_class'] = class_id
        return context


class FeeReportView(LoginRequiredMixin, TemplateView):
    template_name = 'reports/fee_report.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        class_id = self.request.GET.get('class', '')
        term = self.request.GET.get('term', '')
        year = self.request.GET.get('year', datetime.now().year)

        students = Student.objects.filter(is_active=True)
        if class_id:
            students = students.filter(class_grade_id=class_id)

        report_data = []
        for student in students:
            payments = FeePayment.objects.filter(
                student=student,
                academic_year=year,
            )
            if term:
                payments = payments.filter(term=term)

            total_paid = payments.aggregate(total=Sum('amount_paid'))['total'] or 0

            report_data.append({
                'student': student,
                'total_paid': total_paid,
                'balance': student.fee_balance,
                'total_fees': total_paid + student.fee_balance,
            })

        context['report_data'] = report_data
        context['classes'] = ClassGrade.objects.all()
        context['terms'] = [(1, 'Term 1'), (2, 'Term 2'), (3, 'Term 3')]
        context['selected_class'] = class_id
        context['selected_term'] = term
        context['selected_year'] = year
        context['years'] = ['2024', '2025', '2026']
        return context


class StudentReportCardView(LoginRequiredMixin, TemplateView):
    template_name = 'reports/report_card.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        student_id = kwargs.get('student_id')
        exam_id = self.request.GET.get('exam', '')

        student = get_object_or_404(Student, id=student_id)
        context['student'] = student

        if exam_id:
            exam = get_object_or_404(Exam, id=exam_id)
            results = ExamResult.objects.filter(
                exam=exam, student=student
            ).select_related('subject')

            total_marks = sum(float(r.marks_obtained) for r in results)
            total_possible = sum(r.subject.max_marks for r in results)
            percentage = (total_marks / total_possible * 100) if total_possible > 0 else 0

            # GPA calculation (4.0 scale)
            grade_points = {'A': 4.0, 'B': 3.0, 'C': 2.0, 'D': 1.0, 'E': 0.5, 'F': 0.0}
            total_points = sum(grade_points.get(r.grade, 0) for r in results)
            gpa = total_points / len(results) if results else 0

            context['exam'] = exam
            context['results'] = results
            context['total_marks'] = total_marks
            context['total_possible'] = total_possible
            context['percentage'] = round(percentage, 2)
            context['gpa'] = round(gpa, 2)
            context['grade'] = (
                'A' if percentage >= 80 else
                'B' if percentage >= 70 else
                'C' if percentage >= 60 else
                'D' if percentage >= 50 else
                'E' if percentage >= 40 else 'F'
            )

        context['exams'] = Exam.objects.filter(
            class_grade=student.class_grade, is_published=True
        )
        context['selected_exam'] = exam_id
        return context

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import date, timedelta
import random

User = get_user_model()


class Command(BaseCommand):
    help = 'Seeds the database with sample data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding data...')

        # Create admin user
        if not User.objects.filter(username='admin').exists():
            admin = User.objects.create_superuser(
                username='admin',
                email='admin@school.com',
                password='admin123',
                first_name='System',
                last_name='Admin',
                role='admin',
            )
            self.stdout.write(self.style.SUCCESS('Created admin user (admin/admin123)'))

        # Create sample users
        teachers_data = [
            {'username': 'teacher1', 'password': 'teacher123', 'first_name': 'John', 'last_name': 'Kamau', 'email': 'jkamau@school.com'},
            {'username': 'teacher2', 'password': 'teacher123', 'first_name': 'Jane', 'last_name': 'Wanjiku', 'email': 'jwanjiku@school.com'},
            {'username': 'teacher3', 'password': 'teacher123', 'first_name': 'Peter', 'last_name': 'Ochieng', 'email': 'pochieng@school.com'},
        ]
        for t in teachers_data:
            if not User.objects.filter(username=t['username']).exists():
                User.objects.create_user(
                    username=t['username'],
                    email=t['email'],
                    password=t['password'],
                    first_name=t['first_name'],
                    last_name=t['last_name'],
                    role='teacher',
                )
                self.stdout.write(f"Created teacher {t['username']}/{t['password']}")

        students_data = [
            {'username': 'student1', 'password': 'student123', 'first_name': 'Alice', 'last_name': 'Muthoni', 'email': 'amuthoni@school.com'},
            {'username': 'student2', 'password': 'student123', 'first_name': 'Bob', 'last_name': 'Kiprop', 'email': 'bkiprop@school.com'},
            {'username': 'student3', 'password': 'student123', 'first_name': 'Carol', 'last_name': 'Akinyi', 'email': 'cakinyi@school.com'},
            {'username': 'student4', 'password': 'student123', 'first_name': 'David', 'last_name': 'Mwangi', 'email': 'dmwangi@school.com'},
            {'username': 'student5', 'password': 'student123', 'first_name': 'Eve', 'last_name': 'Nyaboke', 'email': 'enyaboke@school.com'},
        ]
        for s in students_data:
            if not User.objects.filter(username=s['username']).exists():
                User.objects.create_user(
                    username=s['username'],
                    email=s['email'],
                    password=s['password'],
                    first_name=s['first_name'],
                    last_name=s['last_name'],
                    role='student',
                )
                self.stdout.write(f"Created student {s['username']}/{s['password']}")

        parents_data = [
            {'username': 'parent1', 'password': 'parent123', 'first_name': 'Grace', 'last_name': 'Mwangi', 'email': 'gmwangi@email.com'},
            {'username': 'parent2', 'password': 'parent123', 'first_name': 'Henry', 'last_name': 'Kamau', 'email': 'hkamau@email.com'},
        ]
        for p in parents_data:
            if not User.objects.filter(username=p['username']).exists():
                User.objects.create_user(
                    username=p['username'],
                    email=p['email'],
                    password=p['password'],
                    first_name=p['first_name'],
                    last_name=p['last_name'],
                    role='parent',
                )
                self.stdout.write(f"Created parent {p['username']}/{p['password']}")

        # Create classes and sections
        from apps.academics.models import ClassGrade, Section, Subject
        classes = []
        for i, name in enumerate(['Grade 1', 'Grade 2', 'Grade 3', 'Grade 4', 'Grade 5'], start=1):
            cls, created = ClassGrade.objects.get_or_create(
                name=name,
                defaults={
                    'code': f'G{i}',
                    'order': i,
                    'description': f'{name} class'
                }
            )
            if created:
                self.stdout.write(f"Created class {name}")
            classes.append(cls)

            for section_name in ['A', 'B']:
                Section.objects.get_or_create(
                    name=section_name,
                    class_grade=cls,
                    defaults={'code': f'{cls.code}{section_name}'}
                )

        # Create subjects
        subjects_data = [
            {'name': 'Mathematics', 'code': 'MATH', 'type': 'core'},
            {'name': 'English', 'code': 'ENG', 'type': 'core'},
            {'name': 'Kiswahili', 'code': 'KISW', 'type': 'core'},
            {'name': 'Science', 'code': 'SCI', 'type': 'core'},
            {'name': 'Social Studies', 'code': 'SST', 'type': 'core'},
            {'name': 'Physical Education', 'code': 'PE', 'type': 'co_curricular'},
        ]
        subjects = []
        for s in subjects_data:
            subj, created = Subject.objects.get_or_create(
                code=s['code'],
                defaults={
                    'name': s['name'],
                    'subject_type': s['type'],
                }
            )
            if created:
                subj.classes.add(*classes[:3])
                self.stdout.write(f"Created subject {s['name']}")
            subjects.append(subj)

        # Assign teachers to subjects and classes
        from apps.teachers.models import Teacher
        teacher_users = User.objects.filter(role='teacher')
        for i, t_user in enumerate(teacher_users):
            teacher, created = Teacher.objects.get_or_create(
                user=t_user,
                defaults={
                    'date_of_birth': date(1990, 1, 1),
                    'gender': 'male' if i % 2 == 0 else 'female',
                    'qualification': "Bachelor's Degree in Education",
                    'experience_years': random.randint(3, 15),
                    'address': '123 School Lane',
                    'city': 'Nairobi',
                    'state': 'Nairobi',
                    'postal_code': '00100',
                }
            )
            if created:
                if i < len(subjects):
                    teacher.subjects.add(subjects[i])
                    teacher.classes.add(classes[i])
                self.stdout.write(f"Created teacher profile for {t_user.get_full_name()}")

        # Create students
        from apps.students.models import Student
        student_users = User.objects.filter(role='student')
        for i, s_user in enumerate(student_users):
            cls = classes[i % len(classes)]
            section = cls.sections.first()
            Student.objects.get_or_create(
                user=s_user,
                defaults={
                    'date_of_birth': date(2010, 1, 1),
                    'gender': 'female' if i % 2 == 0 else 'male',
                    'class_grade': cls,
                    'section': section,
                    'address': '456 Student Ave',
                    'city': 'Nairobi',
                    'state': 'Nairobi',
                    'postal_code': '00100',
                    'fee_balance': random.choice([0, 5000, 10000, 15000]),
                }
            )
            self.stdout.write(f"Created student profile for {s_user.get_full_name()}")

        # Create some exams
        from apps.academics.models import Exam
        for cls in classes[:3]:
            for term in [1, 2]:
                exam, created = Exam.objects.get_or_create(
                    name='End of Term Examination',
                    term=term,
                    academic_year='2026',
                    class_grade=cls,
                    defaults={
                        'start_date': date(2026, 3, 1) if term == 1 else date(2026, 7, 1),
                        'end_date': date(2026, 3, 15) if term == 1 else date(2026, 7, 15),
                        'is_published': True,
                    }
                )
                if created:
                    self.stdout.write(f"Created exam for {cls.name} Term {term}")

                    # Add results
                    from apps.academics.models import ExamResult
                    students = Student.objects.filter(class_grade=cls)
                    for student in students:
                        for subject in cls.subjects.all():
                            marks = random.uniform(30, 100)
                            ExamResult.objects.get_or_create(
                                student=student,
                                exam=exam,
                                subject=subject,
                                defaults={
                                    'marks_obtained': round(marks, 2),
                                }
                            )

        # Create some announcements
        from apps.communication.models import Announcement
        admin_user = User.objects.filter(is_superuser=True).first()
        Announcement.objects.get_or_create(
            title='Welcome to the New Academic Year',
            defaults={
                'content': 'Welcome back to school! The new academic year 2026 has begun. Please ensure all fees are paid by the end of this month.',
                'created_by': admin_user,
                'priority': 'high',
                'audience': 'all',
                'pinned': True,
            }
        )

        # Create attendance records
        from apps.attendance.models import Attendance
        today = timezone.now().date()
        for student in Student.objects.all():
            for day_offset in range(10):
                d = today - timedelta(days=day_offset)
                if d.weekday() < 5:  # Weekdays only
                    Attendance.objects.get_or_create(
                        student=student,
                        date=d,
                        defaults={
                            'status': random.choices(
                                ['present', 'present', 'present', 'absent', 'late'],
                                weights=[60, 20, 10, 5, 5]
                            )[0],
                            'class_grade': student.class_grade,
                            'marked_by': admin_user,
                        }
                    )

        # Create fee structure
        from apps.finance.models import FeeStructure
        for cls in classes[:3]:
            FeeStructure.objects.get_or_create(
                name='Annual Tuition Fee',
                class_grade=cls,
                term=1,
                academic_year='2026',
                defaults={
                    'amount': random.choice([45000, 55000, 65000]),
                    'due_date': date(2026, 3, 31),
                }
            )

        self.stdout.write(self.style.SUCCESS('Database seeded successfully!'))
        self.stdout.write('')
        self.stdout.write('Default login credentials:')
        self.stdout.write('  Admin:   admin / admin123')
        self.stdout.write('  Teacher: teacher1 / teacher123')
        self.stdout.write('  Student: student1 / student123')
        self.stdout.write('  Parent:  parent1 / parent123')

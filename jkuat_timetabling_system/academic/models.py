from django.db import models

class Faculty(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Department(models.Model):
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Programme(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    code = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=250)

    def __str__(self):
        return f"{self.code} - {self.name}"

class Course(models.Model):
    programme = models.ForeignKey(Programme, on_delete=models.CASCADE)
    code = models.CharField(max_length=50)
    name = models.CharField(max_length=250)
    duration_minutes = models.PositiveIntegerField(default=120)
    session_type = models.CharField(max_length=50, default="LECTURE")

    def __str__(self):
        return f"{self.code} - {self.name}"

class AcademicPeriod(models.Model):
    academic_year = models.CharField(max_length=20)
    semester = models.CharField(max_length=50)
    is_active = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.academic_year} - {self.semester}"

class StudentGroup(models.Model):
    programme = models.ForeignKey(Programme, on_delete=models.CASCADE)
    name = models.CharField(max_length=150)
    student_count = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name

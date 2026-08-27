from django.db import models
from academic.models import AcademicPeriod, Course
from facilities.models import Room
from timetabling.models import Lecturer

class Examination(models.Model):
    TYPE = [
        ("MAIN", "Main"),
        ("SUPPLEMENTARY", "Supplementary"),
    ]
    period = models.ForeignKey(AcademicPeriod, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    exam_type = models.CharField(max_length=20, choices=TYPE)
    duration_minutes = models.PositiveIntegerField(default=180)

class ExaminationSession(models.Model):
    examination = models.ForeignKey(Examination, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()

class InvigilationDuty(models.Model):
    session = models.ForeignKey(ExaminationSession, on_delete=models.CASCADE)
    lecturer = models.ForeignKey(Lecturer, on_delete=models.CASCADE)

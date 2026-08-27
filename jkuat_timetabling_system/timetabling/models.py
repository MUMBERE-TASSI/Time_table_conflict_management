from django.db import models
from academic.models import AcademicPeriod, Course, StudentGroup
from facilities.models import Room

class Lecturer(models.Model):
    name = models.CharField(max_length=200)
    staff_number = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class TimeSlot(models.Model):
    day = models.CharField(max_length=20)
    start_time = models.TimeField()
    end_time = models.TimeField()

    def __str__(self):
        return f"{self.day} {self.start_time}-{self.end_time}"

class Timetable(models.Model):
    STATUS_CHOICES = [
        ("DRAFT", "Draft"),
        ("VALIDATING", "Validating"),
        ("APPROVED", "Approved"),
        ("PUBLISHED", "Published"),
        ("ARCHIVED", "Archived"),
    ]
    period = models.ForeignKey(AcademicPeriod, on_delete=models.CASCADE)
    name = models.CharField(max_length=250)
    version = models.PositiveIntegerField(default=1)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="DRAFT")
    optimization_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    published_at = models.DateTimeField(null=True, blank=True)

class TimetableEntry(models.Model):
    timetable = models.ForeignKey(Timetable, on_delete=models.CASCADE, related_name="entries")
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    student_group = models.ForeignKey(StudentGroup, on_delete=models.CASCADE)
    lecturer = models.ForeignKey(Lecturer, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    timeslot = models.ForeignKey(TimeSlot, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.course} - {self.student_group}"

from django.db import models
from timetabling.models import Timetable, TimetableEntry

class Conflict(models.Model):
    SEVERITY = [
        ("HARD", "Hard"),
        ("SOFT", "Soft"),
    ]
    TYPE = [
        ("STUDENT", "Student"),
        ("LECTURER", "Lecturer"),
        ("ROOM", "Room"),
        ("CAPACITY", "Capacity"),
        ("AVAILABILITY", "Availability"),
        ("OTHER", "Other"),
    ]
    timetable = models.ForeignKey(Timetable, on_delete=models.CASCADE)
    entry_a = models.ForeignKey(TimetableEntry, on_delete=models.CASCADE, related_name="conflicts_a")
    entry_b = models.ForeignKey(TimetableEntry, on_delete=models.CASCADE, null=True, blank=True, related_name="conflicts_b")
    conflict_type = models.CharField(max_length=30, choices=TYPE)
    severity = models.CharField(max_length=10, choices=SEVERITY)
    description = models.TextField()
    resolved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

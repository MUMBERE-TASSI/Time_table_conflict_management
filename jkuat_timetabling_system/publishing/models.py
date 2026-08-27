from django.db import models
from timetabling.models import Timetable

class Publication(models.Model):
    timetable = models.OneToOneField(Timetable, on_delete=models.CASCADE)
    title = models.CharField(max_length=250)
    published_by = models.ForeignKey("auth.User", on_delete=models.PROTECT)
    published_at = models.DateTimeField(auto_now_add=True)
    public = models.BooleanField(default=False)

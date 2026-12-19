from django.db import models


class DatasetRecord(models.Model):

    student_id = models.CharField(max_length=20, unique=True)

    study_hours = models.FloatField()
    sleep_hours = models.FloatField()
    physical_activity_hours = models.FloatField()
    social_hours = models.FloatField()
    extracurricular_hours = models.FloatField()

    gpa = models.FloatField()

    stress_level = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.student_id} - GPA: {self.gpa}"

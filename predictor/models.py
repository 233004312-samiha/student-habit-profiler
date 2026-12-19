from django.db import models
from django.conf import settings


class Prediction(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="predictions"
    )

    study_hours = models.FloatField()
    sleep_hours = models.FloatField()
    physical_activity_hours = models.FloatField()
    social_hours = models.FloatField()
    extracurricular_hours = models.FloatField()

    predicted_gpa = models.FloatField()

    model_version = models.CharField(max_length=50)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - Predicted GPA: {self.predicted_gpa}"

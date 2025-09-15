from django.db import models

class Bmi(models.Model):
    result = models.FloatField()
    category = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
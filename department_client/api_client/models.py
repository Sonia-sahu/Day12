from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    head_of_department = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name

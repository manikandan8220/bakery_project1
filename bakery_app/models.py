from django.db import models

class Address(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    mobile = models.CharField(max_length=15)
    notes = models.TextField(blank=True, null=True)
    address = models.TextField()

    def __str__(self):
        return f"{self.name} - {self.mobile}"

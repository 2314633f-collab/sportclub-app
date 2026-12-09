from django.db import models
from django.contrib.auth.models import User

class Coach(models.Model):
    name = models.CharField(max_length=100)
    experience = models.IntegerField(default=1)

    def __str__(self):
        return self.name


class Athlete(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    surname = models.CharField(max_length=100, default="")
    name = models.CharField(max_length=100)
    sport = models.CharField(max_length=100)
    age = models.IntegerField()
    coach = models.ForeignKey(Coach, on_delete=models.SET_NULL, null=True, blank=True)
    image = models.ImageField(upload_to='athletes/', blank=True, null=True)

    def __str__(self):
        return f"{self.name} {self.surname}"


class Tournament(models.Model):
    title = models.CharField(max_length=150)
    date = models.DateField()
    athletes = models.ManyToManyField(Athlete, related_name='tournaments', blank=True)

    def __str__(self):
        return self.title
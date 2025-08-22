from django.db import models

# Create your models here.
class User(models.Model):
    userid = models.AutoField(primary_key=True)
    fName = models.CharField(max_length=120)
    lName = models.CharField(max_length=120)
    username = models.CharField(max_length=120)
    dob = models.DateField()
    handicap = models.FloatField()
    # profilePic = models.ImageField(upload_to="profilePics/", blank=True,) # how tf does this work?


class Group(models.Model):
    groupid = models.AutoField(primary_key=True)
    groupName = models.CharField(max_length=120)
    numMembers = models.IntegerField()
    description = models.TextField()

class Course(models.Model):
    courseid = models.AutoField(primary_key=True)
    courseName = models.CharField(max_length=120)
    scoreFull = models.IntegerField()
    scoreHalf = models.IntegerField()

class Statistics(models.Model):
    score = models.IntegerField()
    date = models.DateField()

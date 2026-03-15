from django.db import models

class TeacherInfoModel(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    address = models.TextField()
    designation = models.CharField(max_length=150)

    def _str_(self):
        return self.name

class StudentInfoModel(models.Model):
    name = models.CharField(max_length=150)
    roll_no = models.CharField(max_length=150)
    dept = models.CharField(max_length=150)


# Create your models here.

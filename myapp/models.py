from django.db import models

# Create your models here.
class Student(models.Model):
  id = models.AutoField(primary_key=True)
  name = models.CharField(max_length=20)
  roll = models.IntegerField(max_length=20)
  email = models.EmailField(max_length=40)
  mobile = models.IntegerField(max_length=13)
  branch = models.CharField(max_length=20)
  question_id = models.IntegerField(max_length=20)
  # After Submit
  total_questions = models.IntegerField(default=0)
  obtained_marks = models.IntegerField(default=0)
  not_attempted = models.IntegerField(default=0)

  def __str__(self):
    return self.name
  
class Question(models.Model):
  id = models.AutoField(primary_key=True)
  question_text = models.CharField(max_length=100)
  option1 = models.CharField(max_length=30)
  option2 = models.CharField(max_length=30)
  option3 = models.CharField(max_length=30)
  option4 = models.CharField(max_length=30)
  correct_option = models.IntegerField(max_length=3)

class Examcode(models.Model):
  id = models.AutoField(primary_key=True)
  code = models.CharField(max_length=50)

  def __str__(self):
    return self.code
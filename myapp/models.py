from django.db import models

# Create your models here.
class Student(models.Model):
    GENDER_CHOICE=[
        ('M','male'),
        ('F','female'),
        ('O','other'),
    ]

    name=models.CharField(max_length=100)
    age=models.IntegerField()
    email=models.EmailField(unique=True)
    gender=models.CharField(max_length=1,choices=GENDER_CHOICE)
    course=models.CharField(max_length=100)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.name} - {self.course}'

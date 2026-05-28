from django.db import models
from django.contrib.auth.models import User
class Student(models.Model):
    user=models.ForeignKey(User,on_delete=models.SET_NULL, null=True)
    std_id=models.IntegerField(primary_key=True)
    name=models.CharField(max_length=20)
    dob=models.DateField()
    address=models.CharField(null=True , blank=True)
    std_img=models.ImageField(upload_to="Student Image" ,null=True, blank=True)

    def __str__(self)->str:
        return self.name
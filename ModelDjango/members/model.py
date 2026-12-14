from django.db import models
class Member(mmodels.Model):
    firstname=models.CharField(max_length=255)
    lastname=models.CharField(max_length=255) 
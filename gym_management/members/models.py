from django.db import models


class Member(models.Model):

    MEMBERSHIP_CHOICES = [
        ('Basic', 'Basic'),
        ('Standard', 'Standard'),
        ('Premium', 'Premium'),
    ]

    name = models.CharField(max_length=100)
    age = models.IntegerField()
    city = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField(unique=True)

    membership_type = models.CharField(
        max_length=20,
        choices=MEMBERSHIP_CHOICES
    )

    personal_trainer = models.BooleanField(default=False)

    joining_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name
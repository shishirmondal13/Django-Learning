
from django.db import models
from django.contrib.auth.models import User


class District(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Upazila(models.Model):
    district = models.ForeignKey(
        District,
        on_delete=models.CASCADE,
        related_name='upazilas'
    )
    name = models.CharField(max_length=100)

    class Meta:
        unique_together = ('district', 'name')

    def __str__(self):
        return f"{self.name} - {self.district.name}"


class AdminProfile(models.Model):

    ROLE_CHOICES = [
        ('district_admin', 'District Admin'),
        ('upazila_admin', 'Upazila Admin'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='admin_profile'
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES
    )

    district = models.ForeignKey(
        District,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    upazila = models.ForeignKey(
        Upazila,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.role}"

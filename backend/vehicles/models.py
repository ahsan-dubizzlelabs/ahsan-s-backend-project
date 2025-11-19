from django.db import models
from django.core.validators import RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError

class Vehicles(models.Model):
    name = models.CharField(
        max_length=255,
        blank=False,
        null=False,
        db_index=True
    )
    
    email = models.EmailField(
        unique=True,
        blank=False,
        null=False,
        db_index=True
    )
    
    mobile_number = models.CharField(
        max_length=15,
        validators=[
            RegexValidator(
                regex=r'^\d{7,15}$',
                message='Mobile number must be 7-15 digits.'
            )
        ],
        blank=False,
        db_index=True
    )
    
    vehicle_number = models.CharField(
        max_length=15,
        unique=True,
        validators=[
            RegexValidator(
                regex=r'^[A-Za-z0-9]{4,15}$',
                message='Vehicle number must be alphanumeric and 4-15 characters long.'
            )
        ],
        blank=False,
        null=False,
        db_index=True
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ['-created_at']  
        indexes = [
            models.Index(fields=['email']),                # Creates index instaed of scanning whole table fetch from particular index
            models.Index(fields=['mobile_number']),        # Database creates structure ussually a B-tree that stores each value of colum pointer to row
            models.Index(fields=['vehicle_number']),
            models.Index(fields=['name']),
        ]

    def clean(self):                      # It is calls by full_clean() down below
    
        if self.email:
            self.email = self.email.lower()


        if self.vehicle_number:
            self.vehicle_number = self.vehicle_number.upper()

    def save(self, *args, **kwargs):
        self.full_clean()                  # runs fields validations.   # saves data to the database
        super().save(*args, **kwargs)      # runs model validation.
                                           # Check Uniqness etc.
    def __str__(self):
        return f"{self.name} - {self.vehicle_number}"


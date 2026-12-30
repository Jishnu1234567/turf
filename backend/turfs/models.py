
from django.conf import settings
from django.db import models


class SportCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=100, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Sport Categories'

    def __str__(self):
        return self.name


class Turf(models.Model):

    SURFACE_CHOICES = [
        ('NATURAL_GRASS', 'Natural Grass'),
        ('ARTIFICIAL_GRASS', 'Artificial Grass'),
        ('ASTRO_TURF', 'Astro Turf'),
        ('WOODEN', 'Wooden'),
        ('CONCRETE', 'Concrete'),
        ('OTHER', 'Other'),
    ]

    APPROVAL_CHOICES = [
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    ]

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='owned_turfs'
    )

    name = models.CharField(max_length=200)
    description = models.TextField()

    sports = models.ManyToManyField(
        SportCategory,
        related_name='turfs'
    )

    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)

    latitude = models.DecimalField(
        max_digits=10,
        decimal_places=7,
        null=True,
        blank=True
    )

    longitude = models.DecimalField(
        max_digits=10,
        decimal_places=7,
        null=True,
        blank=True
    )

    surface_type = models.CharField(
        max_length=30,
        choices=SURFACE_CHOICES,
        default='ARTIFICIAL_GRASS'
    )

    price_per_hour = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    max_players = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    opening_time = models.TimeField()
    closing_time = models.TimeField()

    approval_status = models.CharField(
        max_length=20,
        choices=APPROVAL_CHOICES,
        default='PENDING'
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class TurfImage(models.Model):
    turf = models.ForeignKey(
        Turf,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(upload_to='turfs/')

    is_primary = models.BooleanField(default=False)

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Image - {self.turf.name}"

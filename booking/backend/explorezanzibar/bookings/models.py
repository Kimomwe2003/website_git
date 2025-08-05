from django.db import models
# Create your models here.

class Booking(models.Model):
    DESTINATION_CHOICES = [
        ('stoneTown', 'Stone Town'),
        ('nungwi', 'Nungwi Beach'),
        ('kendwa', 'Kendwa Beach'),
        ('jozaniForest', 'Jozani Forest'),
        ('spiceFarms', 'Spice Farms'),
        ('prisonIsland', 'Prison Island'),
        ('pajeBeach', 'Paje Beach'),
    ]

    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    destination = models.CharField(max_length=20, choices=DESTINATION_CHOICES)
    check_in = models.DateField()
    check_out = models.DateField()
    special_requests = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Booking for {self.full_name} to {self.get_destination_display()}"

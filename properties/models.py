from django.db import models

# Create your models here.
class Property(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=255)

    def __str__(self):
        return self.title
    
class Unit(models.Model):
    UNIT_TYPES = (
        ('studio', 'Studio'),
        ('1_bedroom', '1 Bedroom'),
        ('2_bedroom', '2 Bedroom'),
        ('3_bedroom', '3 Bedroom'),
        ('bedsitter', 'Bedsitter'),
        ('single_room', 'Single Room'),
    )
    property = models.ForeignKey(Property, related_name='units', on_delete=models.CASCADE)
    unit_number = models.CharField(max_length=50)
    unit_type = models.CharField(max_length=20, choices=UNIT_TYPES)
    is_vacant = models.BooleanField(default=True)
    rent_amount = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.property.title} - {self.unit_number} ({self.get_unit_type_display()})"
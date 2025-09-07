from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField
from multiselectfield import MultiSelectField


TYPE_CHOICES = (
    ('свободно', 'свободно'),
    ('забронировано', 'забронировано'),
    ('занято', 'занято')
)


PROPERTY_CHOICES = (
    ('apartment', 'apartment'),
    ('house', 'house'),
    ('studio ', 'studio '),
)


RULES_CHOICES = (
    ('no_smoking', 'no_smoking'),
    ('pets_allowed', 'pets_allowed'),
    ('wheelchair_access', 'wheelchair_access'),
    ('there_guarded', 'there_guarded')
)


class UserProfile(AbstractUser):
    phone_number = PhoneNumberField(null=True, blank=True)
    STATUS_CHOICES = (
        ('guest', 'guest'),
        ('host', 'host')
    )
    status = models.CharField(choices=STATUS_CHOICES, max_length=16, default='guest')
    avatar = models.ImageField(upload_to='avatar_image/')

    def __str__(self):
        return f'{self.last_name, self.first_name}'


class City(models.Model):
    city_image = models.ImageField(upload_to='city_image', null=True, blank=True)
    city_name = models.CharField(max_length=32)
    def __str__(self):
        return f'{self.city_name}'


class Property(models.Model):
    title = models.CharField(max_length=54)
    description = models.TextField()
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='properties')
    address = models.CharField(max_length=64)
    property_type =models.CharField(choices=PROPERTY_CHOICES, max_length=65, default='house')
    rules = MultiSelectField(max_length=112, choices=RULES_CHOICES, max_choices=4)
    max_guests = models.IntegerField()
    bedrooms = models.IntegerField()
    bathrooms = models.IntegerField()
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='properties')
    is_active = models.BooleanField()

    def get_avg_rating(self):
        total = self.reviews.all()
        if total.exists():
            return round(sum([i.rating for i in total]) / total.count(),1)
        return 0

    def __str__(self):
        return f'{self.title}'


class PropertyImage(models.Model):
    image = models.ImageField(upload_to='property_image/')
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='images')
    def __str__(self):
        return f'{self.property}'


class Booking(models.Model):
    guest  = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='booking')
    check_in=models.DateTimeField()
    check_out = models.DateTimeField()
    status = models.CharField(choices=TYPE_CHOICES, max_length=111, default='забронировано')
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.guest, self.property}'


class Review(models.Model):
    guest = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1, 11)], null=True, blank=True)
    comment = models.TextField( null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.guest, self.property}'
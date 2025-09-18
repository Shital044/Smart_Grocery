from django.db import models
from django.utils import timezone

class User(models.Model):
    username = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)  # hashed later

    def __str__(self):
        return self.username
from django.db import models

# Create your models here.
from django.contrib.auth.models import User

class GroceryItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    quantity = models.PositiveIntegerField(default=0)
    purchase = models.DateField()
    expiry = models.DateField()
    supplier = models.CharField(max_length=100, blank=True, null=True)
    price = models.PositiveIntegerField(default=0)
    mrp = models.PositiveIntegerField(default=0)
    quantity_wasted = models.FloatField(default=0)
    waste_date = models.DateField(blank=True, null=True)
    waste_reason = models.CharField(max_length=100, blank=True, null=True)
    sold_quantity = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name


    # --- Utility functions ---
    @property
    def remaining_quantity(self):
        """How much is left in stock"""
        return self.quantity - (self.sold_quantity + self.quantity_wasted)

    @property
    def sold_value(self):
        """Total revenue from sold items"""
        return self.sold_quantity * self.mrp

    @property
    def wasted_value(self):
        """Total loss from waste"""
        return self.quantity_wasted * self.price

    @property
    def savings(self):
        """Value saved = Used items (not wasted)"""
        return (self.quantity - self.quantity_wasted) * self.mrp


class WastedItem(models.Model):
    item_name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    quantity_wasted = models.FloatField()
    waste_date = models.DateField()
    reason = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.item_name} - {self.quantity_wasted}"


from django.contrib.auth.models import User

class WastedGroceryItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=200)
    quantity = models.IntegerField(default=1)
    reason = models.CharField(
        max_length=255,
        choices=[
            ('expired', 'Expired'),
            ('damaged', 'Damaged'),
            ('manual', 'Manually Discarded')
        ]
    )
    waste_date = models.DateTimeField(blank=True, null=True)


# user name
from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    store_name = models.CharField(max_length=100)

    def __str__(self):
        return self.store_name

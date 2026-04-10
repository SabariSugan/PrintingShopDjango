from django.db import models

class Order(models.Model):
    STATUS_CHOICES = [
        ("Pending", "Pending"),
        ("In Progress", "In Progress"),
        ("Completed", "Completed"),
    ]

    PRODUCT_CHOICES = [
        ("Greeting Card", "Greeting Card"),
        ("Visiting Card", "Visiting Card"),
        ("Wedding Card", "Wedding Card"),
        ("Poster", "Poster"),
        ("Banner", "Banner"),
    ]

    customer_name = models.CharField(max_length=100)
    product = models.CharField(max_length=100, choices=PRODUCT_CHOICES)

    quantity = models.IntegerField()
    price_per_unit = models.IntegerField()

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Pending")
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def total_amount(self):
        return self.quantity * self.price_per_unit

    def __str__(self):
        return self.customer_name
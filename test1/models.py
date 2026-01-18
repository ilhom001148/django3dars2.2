from django.db import models


class House(models.Model):
    title = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    rooms = models.PositiveIntegerField()
    area = models.DecimalField(max_digits=8, decimal_places=2)
    floor = models.PositiveIntegerField()
    desc = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

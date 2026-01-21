from  django.db import models


class Uylar(models.Model):
    manzil = models.CharField(max_length=100)
    xonalar_soni = models.IntegerField()
    narxi = models.DecimalField(max_digits=10, decimal_places=2)
    kvadrati = models.IntegerField()

    TUR_CHOICES = [
        ('hovli', 'Hovli'),
        ('kvartira', 'Kvartira'),
    ]
    turi = models.CharField(max_length=20, choices=TUR_CHOICES, default='hovli')

    def __str__(self):
        return self.manzil

class Taomlar(models.Model):
    nomi = models.CharField(max_length=100)
    narxi = models.DecimalField(max_digits=10, decimal_places=2)
    tayyorlanish_vaqti = models.PositiveIntegerField()
    kaloriya = models.FloatField()

    def __str__(self):
        return self.nomi
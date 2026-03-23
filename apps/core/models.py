from django.db import models

# Create your models here.
from django.db import models

class Professional(models.Model):
    name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.IntegerField()
    nacionality = models.CharField(max_length=100)
    frelance = models.BooleanField(default=True) # Mantengo tu typo "frelance" para que coincida con tu HTML
    adress = models.CharField(max_length=255)    # Mantengo "adress"
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    lenguages = models.CharField(max_length=200) # Mantengo "lenguages"
    facebook_url = models.URLField(blank=True, null=True)
    twitter_url = models.URLField(blank=True, null=True)
    youtube_url = models.URLField(blank=True, null=True)
    dribbble_url = models.URLField(blank=True, null=True)


    def __str__(self):
        return self.name
    
class skill(models.Model):
    nombre = models.CharField(max_length=100)
    porcentaje = models.IntegerField()

    def __str__(self):
        return self.nombre
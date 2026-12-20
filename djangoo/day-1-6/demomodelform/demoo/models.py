from django.db import models

# Create your models here.
class post(models.Model):
    Name = models.CharField(max_length=50)
    Email = models.EmailField()

    def __str__(self):
        return f"{self.Name} {self.Email}"
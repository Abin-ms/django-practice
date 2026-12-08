from django.db import models

# Create your models here.
class home(models.Model):
    task = models.CharField(max_length=30)
    desc = models.TextField(max_length=400)

    def __str__(self):
        return self.task

class home2(models.Model):
    task = models.CharField(max_length=30)
    desc = models.TextField(max_length=400)

    def __str__(self):
        return self.task

class home3(models.Model):
    task = models.CharField(max_length=30)
    desc = models.TextField(max_length=400)
    
    def __str__(self):
        return self.task
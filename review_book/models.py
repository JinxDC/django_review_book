from django.db import models

class Review(models.Model):
    author = models.CharField(max_length = 20)
    title = models.CharField(max_length = 20)
    description = models.TextField(max_length = 200)
    date = models.DateField(auto_now = True)
    rating = models.IntegerField()


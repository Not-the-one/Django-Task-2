from django.db import models

class Books(models.Model):
    title = models.CharField()
    author = models.CharField()
    price = models.IntegerField()
    pages = models.IntegerField()
    language = models.CharField()
    image=models.ImageField(upload_to='books', null=True, blank=True)

    def __str__(self):
        return self.title
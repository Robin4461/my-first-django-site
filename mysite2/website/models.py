from django.db import models
import datetime



class Contact(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    subject = models.CharField(max_length=400)
    message = models.TextField()
    send_date = models.DateField(default=datetime.datetime.today())


    class Meta:
        ordering = ['-send_date']

    
    def __str__(self):
        return f'{self.name} - {self.id}'


    def summery(self):
        return self.message[:60]
    


class NewsLetter(models.Model):
    email = models.EmailField()


    def __str__(self):
        return self.email
from django.db import models

# Create your models here.
from django.db import models
class Contact(models.Model):
    name = models.CharField(max_length=40)       # column: name (varchar(40))
    email = models.EmailField(max_length=40)     # column: email (varchar, validated as email)
    content = models.TextField(max_length=400)   # column: content (text)
    number = models.CharField(max_length=10)     # column: number (varchar(10))
def __str__(self):
    return f"{self.name} {self.email} {self.content} {self.number}"
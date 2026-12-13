from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=50)
    
    def __str__(self):
            return self.name

class Certificate(models.Model):
    title = models.CharField(max_length=300)
    linke = models.CharField(max_length=200, blank=True, null=True)
    photo = models.ImageField(upload_to='cphotos')
    category = models.ForeignKey(Category, on_delete=models.PROTECT, null=True, blank=True)


    def __str__(self):
        return self.title



class Contact(models.Model):
    name = models.CharField(max_length=30)
    email = models.EmailField()
    subject = models.CharField(max_length=80, help_text="اقصى حد  80 حرفً فقط فى العنوان")
    message = models.TextField()



    def __str__(self):
        return self.subject
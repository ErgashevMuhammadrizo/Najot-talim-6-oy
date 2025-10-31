from django.db import models

class Category(models.Model):
    category_name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    picture = models.ImageField(upload_to='categories/', blank=True, null=True)
    deleted = models.BooleanField(default=False)
    def __str__(self):
        return self.category_name
    

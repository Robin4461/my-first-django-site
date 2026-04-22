from django.db import models
from django.utils.timezone import *
from django.contrib.auth.models import User
import datetime
from django.urls import reverse




class Category(models.Model):
    name = models.CharField(max_length=255)

    


    def __str__(self):
        return self.name
    

    
class Post(models.Model):
    title = models.CharField(max_length=300)
    bodytext = models.TextField()
    writer = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    image = models.ImageField(upload_to='blog/', default='blog/default.jpg')
    #tag
    category = models.ManyToManyField(Category)
    counted_view = models.IntegerField(default=0)
    status = models.BooleanField(default=False)
    created_date = models.DateTimeField(default=datetime.datetime.now()) #auto_now_add=True, 
    updated_date = models.DateTimeField(auto_now=True, blank=True)
    published_date = models.DateTimeField(default=datetime.datetime.now())

    class Meta:
        ordering = ['-created_date']
        

    def get_absolute_url(self):
        return reverse('blog:blog-single', kwargs={'blogid':self.id})
    

    def get_absolute_writer(self):
       return reverse('blog:writer', kwargs={'w_username':self.writer})
    
    # def get_absolute_category(self):
    #     self.catname = Category.name()
    #     return reverse('blog:category', kwargs={'cat_name':self.catname})

    



    def __str__(self):
        return f'{self.title} - {self.id}'
    

    def summery(self):
        return self.bodytext[:90] + '...'
    


    
    
class Comments(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    # user = models.ForeignKey(User, on_delete=models.CASCADE)
    # parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='reply')
    name = models.CharField(max_length=255)
    text = models.TextField()
    created_date = models.DateTimeField(default=datetime.datetime.now())
    approved = models.BooleanField(default=False)


 
    def __str__(self):
        return f'{self.post} - {self.name}'
    

    def summery(self):
        return self.bodytext[:10] + '...'
    

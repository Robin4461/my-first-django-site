from django.contrib import admin
from blog.models import *

# Register your models here.



class WriterPost(admin.ModelAdmin):
    date_hierarchy = 'created_date'
    empty_value_display = '-empty-'
    list_display = ('title', 'writer')
    list_filter = ['writer']
    search_fields = ('bodytext', 'title')
    ordering = ['-created_date']


class CommentAdmin(admin.ModelAdmin):
    date_hierarchy = 'created_date'
    list_display = ('name', 'post', 'approved')
    list_filter = ['name', 'post']
    ordering = ['-created_date']


admin.site.register(Category)
admin.site.register(Post, WriterPost)
admin.site.register(Comments, CommentAdmin)

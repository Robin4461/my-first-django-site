from django.contrib import admin
from website.models import *
# Register your models here.


class AdminContact(admin.ModelAdmin):
    date_hierarchy = 'send_date'
    empty_value_display = '-empty-'
    list_display = ('email', 'send_date')
    list_filter = ['email']
    search_fields = ('email', 'message')


class AdminNews(admin.ModelAdmin):
    list_display = ['email']
    list_filter = ['email']


admin.site.register(Contact, AdminContact)
admin.site.register(NewsLetter, AdminNews)
from django.contrib import admin
from .models import *

# Register your models here.
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'content')
    list_filter = ('title',)
    search_fields = ('title',)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('title', 'content')
    list_filter = ('content',)
    search_fields = ('title',)


@admin.register(Home)
class HomeAdmin(admin.ModelAdmin):
    list_display = ('title', 'content')
    list_filter = ('title',)
    search_fields = ('title',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'price')
    list_filter = ('title',)
    search_fields = ('title',)
    prepopulated_fields = {'slug': ('title','price')}


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('title', 'content')
    list_filter = ('title',)
    search_fields = ('title',)


@admin.register(Other)
class OtherAdmin(admin.ModelAdmin):
    list_display = ('title', 'content', 'email','subject')
    search_fields = ('title', 'email', 'subject')
    list_filter = ('title', 'email', 'subject')
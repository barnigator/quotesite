from django.contrib import admin

from .models import *


class QuoteAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'weight', 'likes', 'views', 'time_create', 'photo', 'is_published')
    list_display_links = ('id', 'title')
    search_fields = ('title', 'content')
    list_editable = ('is_published', 'weight')
    list_filter = ('is_published', 'time_create', 'weight', 'likes', 'views')
    prepopulated_fields = {"slug": ("title",)}


class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    list_display_links = ('id', 'name')
    search_fields = ('name',)
    prepopulated_fields = {"slug": ("name",)}


admin.site.register(Quote, QuoteAdmin)
admin.site.register(Category, CategoryAdmin)

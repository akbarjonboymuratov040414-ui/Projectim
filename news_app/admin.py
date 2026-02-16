from django.contrib import admin
from . import models
# Register your models here.

admin.site.register(models.Category)
# admin.site.register(models.News)

@admin.register(models.News)
class NewAdmin(admin.ModelAdmin):
    list_display = ["id","title", "status","image", "created_time"]
    list_filter = ["id", "status", "created_time"]
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ("title",)


@admin.register(models.ContactAdmin)
class NewContact(admin.ModelAdmin):
    list_display = ("name", "email", "created_time")
    search_fields = ("name", "email")
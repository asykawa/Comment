from django.contrib import admin
from .models import *
from modeltranslation.admin import TranslationAdmin


class PropertyImagesInline(admin.TabularInline):
    model = PropertyImage
    extra = 1



@admin.register(City, Review)
class AllAdmin(TranslationAdmin):

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(Property)
class HotelAdmin(AllAdmin):
    inlines =[PropertyImagesInline]





admin.site.register(UserProfile)
admin.site.register(Booking)
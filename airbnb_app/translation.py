from .models import Property, City, Review
from  modeltranslation.translator import TranslationOptions, register



@register(Property)
class ActorTranslationOptions(TranslationOptions):
    fields = ('title', 'description')



@register(City)
class CountryTranslationOptions(TranslationOptions):
    fields = ('city_name',)

@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ('comment',)
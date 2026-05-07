from django.contrib import admin
from jogo.models import Game, Brand

class GameAdmin(admin.ModelAdmin):
    list_display = ('model', 'brand', 'factory_year', 'release_year', 'value', 'photo')
    search_fields = ('model', 'brand__name') 

class BrandAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

admin.site.register(Brand, BrandAdmin)
admin.site.register(Game, GameAdmin)
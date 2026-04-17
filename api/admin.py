from django.contrib import admin 
from .models import Auteur, Emprunt, Livre, Tag 


@admin.register(Auteur) 
class AuteurAdmin(admin.ModelAdmin): 
    list_display = ['nom', 'nationalite', 'date_creation'] 
    search_fields = ['nom', 'nationalite'] 
# Register your models here.

@admin.register(Livre) 
class LivreAdmin(admin.ModelAdmin): 
    list_display = ['titre', 'auteur', 'annee_publication', 'categorie', 'disponible'] 
    list_filter =['categorie', 'disponible']
    search_fields = ['titre', 'isbn']

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['nom']


@admin.register(Emprunt)
class EmpruntAdmin(admin.ModelAdmin):
    list_display = ['utilisateur', 'livre', 'date_emprunt', 'date_retour_prevue', 'rendu']
    list_filter = ['rendu']
    

# Register your models here.

from django.contrib import admin
from .models import Cours,Professeur,Classe

# Register your models here.
class ProfesseurAdmin(admin.ModelAdmin):
    list_display=("id","nom","prenom","specialite","email")

class ClasseAdmin(admin.ModelAdmin):
    list_display=("id","nom_classe","niveau","effectif")

class CoursAdmin(admin.ModelAdmin):
    list_display=("id","titre","description","professeur","classe","date_debut")
    fields=("titre","description","professeur","classe","date_debut")
    search_fields=("titre",)
    list_filter=("professeur","classe","date_debut")


admin.site.register(Professeur,ProfesseurAdmin)
admin.site.register(Classe,ClasseAdmin)
admin.site.register(Cours,CoursAdmin)
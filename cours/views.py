from django.shortcuts import render
from cours.models import Cours ,Professeur,Classe

# Create your views here.
def index(request):
    cours = Cours.objects.all()
    search = request.GET.get('search')
    professeur_id = request.GET.get('professeur')
    classe_id = request.GET.get('classe')
    date_debut = request.GET.get('date_debut')
    
    if search:
        cours = cours.filter(titre__icontains=search)
    if professeur_id:
        cours = cours.filter(professeur_id=professeur_id)
    if classe_id:
        cours = cours.filter(classe_id=classe_id)
    if date_debut:  
        cours = cours.filter(date_debut=date_debut)
    
    return render(request, 'index.html', {
        'cours': cours,
        'professeurs': Professeur.objects.all(),
        'classes': Classe.objects.all(),})

def listProf(request):
    profs=Professeur.objects.all()
    contexte={"profs":profs}
    return render(request,"professeur.html",contexte)

def listGrp(request):
    groupes=Classe.objects.all()
    contexte={"groupes":groupes}
    return render(request,"groupe.html",contexte)

def detail(request, cour_id):
    cour = Cours.objects.get(id=cour_id)
    contexte = {"cour": cour}
    return render(request, "detail.html", contexte)





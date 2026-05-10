from django.db import models

# Create your models here.
class Professeur(models.Model):
    nom=models.CharField(max_length=200)
    prenom=models.CharField(max_length=200)
    specialite=models.CharField(max_length=200)
    email=models.EmailField()

    def __str__(self) -> str:
        return self.nom +" "+ self.prenom

class Classe (models.Model):
    nom_classe=models.CharField(max_length=200)
    niveau=models.CharField(max_length=200)
    effectif=models.IntegerField()

    def __str__(self) -> str:
        return self.nom_classe

class Cours (models.Model):
    titre=models.CharField(max_length=200)
    description=models.TextField()
    professeur=models.ForeignKey(Professeur, on_delete=models.CASCADE)
    classe=models.ForeignKey(Classe, on_delete=models.CASCADE)
    date_debut=models.DateField()

    def __str__(self) -> str:
        return self.titre

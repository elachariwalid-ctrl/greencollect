from django.db import models


class TypeDechet(models.Model):
    TYPES = [
        ('Plastique', 'Plastique'),
        ('Verre', 'Verre'),
        ('Papier', 'Papier'),
        ('Métal', 'Métal'),
    ]
    nom = models.CharField(max_length=50, unique=True)
    code_recyclage = models.CharField(max_length=20)
    consignes = models.TextField(blank=True)

    class Meta:
        verbose_name = "Type de déchet"
        verbose_name_plural = "Types de déchets"

    def __str__(self):
        return self.nom

    def couleur_bootstrap(self):
        """Retourne la couleur Bootstrap selon le type."""
        couleurs = {
            'Verre': 'success',       # vert
            'Papier': 'primary',      # bleu
            'Plastique': 'warning',   # jaune
            'Métal': 'secondary',     # gris
        }
        return couleurs.get(self.nom, 'info')

    def couleur_hex(self):
        couleurs = {
            'Verre': '#28a745',
            'Papier': '#007bff',
            'Plastique': '#ffc107',
            'Métal': '#6c757d',
        }
        return couleurs.get(self.nom, '#17a2b8')


class SiteCollecte(models.Model):
    nom_site = models.CharField(max_length=100)
    adresse = models.CharField(max_length=200)
    capacite_max = models.FloatField(help_text="Capacité maximale en kg")

    class Meta:
        verbose_name = "Site de collecte"
        verbose_name_plural = "Sites de collecte"

    def __str__(self):
        return self.nom_site

    def tonnage_total(self):
        """Calcule le tonnage total collecté sur ce site."""
        from django.db.models import Sum
        result = self.dechet_set.aggregate(total=Sum('quantite'))
        return result['total'] or 0


class Dechet(models.Model):
    type_dechet = models.ForeignKey(TypeDechet, on_delete=models.CASCADE, verbose_name="Type de déchet")
    quantite = models.FloatField(help_text="Quantité en kg")
    site_collecte = models.ForeignKey(SiteCollecte, on_delete=models.CASCADE, verbose_name="Site de collecte")
    date_ramassage = models.DateField(verbose_name="Date de ramassage")

    class Meta:
        verbose_name = "Dépôt de déchet"
        verbose_name_plural = "Dépôts de déchets"
        ordering = ['-date_ramassage']

    def __str__(self):
        return f"{self.type_dechet} — {self.quantite} kg — {self.site_collecte} ({self.date_ramassage})"
class Notification(models.Model):
    notifications=models.CharField(max_length=100)
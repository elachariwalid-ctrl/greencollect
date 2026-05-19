from django.contrib import admin
from django.db.models import Sum
from .models import TypeDechet, SiteCollecte, Dechet


@admin.register(TypeDechet)
class TypeDechetAdmin(admin.ModelAdmin):
    list_display = ('nom', 'code_recyclage', 'consignes')
    search_fields = ('nom',)


@admin.register(SiteCollecte)
class SiteCollecteAdmin(admin.ModelAdmin):
    list_display = ('nom_site', 'adresse', 'capacite_max', 'tonnage_total_affiche')
    search_fields = ('nom_site', 'adresse')

    def tonnage_total_affiche(self, obj):
        total = obj.tonnage_total()
        return f"{total:.1f} kg"
    tonnage_total_affiche.short_description = "Tonnage total collecté"


@admin.register(Dechet)
class DechetAdmin(admin.ModelAdmin):
    list_display = ('type_dechet', 'quantite', 'site_collecte', 'date_ramassage')
    list_filter = ('type_dechet', 'site_collecte', 'date_ramassage')
    search_fields = ('site_collecte__nom_site', 'type_dechet__nom')
    date_hierarchy = 'date_ramassage'

    def changelist_view(self, request, extra_context=None):
        """Affiche le tonnage total en haut de la liste admin."""
        extra_context = extra_context or {}
        from django.db.models import Sum
        total = Dechet.objects.aggregate(total=Sum('quantite'))['total'] or 0
        extra_context['tonnage_global'] = f"{total:.1f} kg"

        # Tonnage par site
        par_site = (
            SiteCollecte.objects
            .annotate(total_kg=Sum('dechet__quantite'))
            .values('nom_site', 'total_kg')
            .order_by('-total_kg')
        )
        extra_context['tonnage_par_site'] = par_site
        return super().changelist_view(request, extra_context=extra_context)


# Personnalisation du titre de l'admin
admin.site.site_header = "GreenCollect — Administration"
admin.site.site_title = "GreenCollect"
admin.site.index_title = "Tableau de bord administrateur"

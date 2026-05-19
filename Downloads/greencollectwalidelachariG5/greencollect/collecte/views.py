from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum, Count
from .models import Dechet, TypeDechet, SiteCollecte,Notification
from .forms import DechetForm, FiltreForm,NotificationForm


@login_required
def tableau_de_bord(request):
    """Page d'accueil avec les statistiques globales."""
    # Compteurs globaux
    total_kg = Dechet.objects.aggregate(total=Sum('quantite'))['total'] or 0
    nb_depots = Dechet.objects.count()
    nb_sites = SiteCollecte.objects.count()

    # Volume par type de déchet
    par_type = (
        TypeDechet.objects.annotate(total_kg=Sum('dechet__quantite'))
        .order_by('-total_kg')
    )

    # Volume par site (top 5)
    par_site = (
        SiteCollecte.objects.annotate(total_kg=Sum('dechet__quantite'))
        .order_by('-total_kg')[:5]
    )

    # Derniers dépôts
    derniers_depots = Dechet.objects.select_related('type_dechet', 'site_collecte').order_by('-date_ramassage')[:10]

    context = {
        'total_kg': total_kg,
        'nb_depots': nb_depots,
        'nb_sites': nb_sites,
        'par_type': par_type,
        'par_site': par_site,
        'derniers_depots': derniers_depots,
    }
    return render(request, 'collecte/tableau_de_bord.html', context)


@login_required
def liste_depots(request):
    """Liste des dépôts avec recherche et filtrage."""
    form = FiltreForm(request.GET or None)
    depots = Dechet.objects.select_related('type_dechet', 'site_collecte').order_by('-date_ramassage')

    if form.is_valid():
        if form.cleaned_data.get('site'):
            depots = depots.filter(site_collecte=form.cleaned_data['site'])
        if form.cleaned_data.get('type_dechet'):
            depots = depots.filter(type_dechet=form.cleaned_data['type_dechet'])
        if form.cleaned_data.get('quantite_min'):
            depots = depots.filter(quantite__gte=form.cleaned_data['quantite_min'])
        if form.cleaned_data.get('date_debut'):
            depots = depots.filter(date_ramassage__gte=form.cleaned_data['date_debut'])
        if form.cleaned_data.get('date_fin'):
            depots = depots.filter(date_ramassage__lte=form.cleaned_data['date_fin'])

    total_filtre = depots.aggregate(total=Sum('quantite'))['total'] or 0

    context = {
        'form': form,
        'depots': depots,
        'total_filtre': total_filtre,
    }
    return render(request, 'collecte/liste_depots.html', context)


@login_required
def ajouter_depot(request):
    """Formulaire d'ajout d'un dépôt."""
    if request.method == 'POST':
        form = DechetForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Dépôt enregistré avec succès !")
            return redirect('liste_depots')
    else:
        form = DechetForm()

    return render(request, 'collecte/ajouter_depot.html', {'form': form})


@login_required
def modifier_depot(request, pk):
    """Modification d'un dépôt existant."""
    depot = get_object_or_404(Dechet, pk=pk)
    if request.method == 'POST':
        form = DechetForm(request.POST, instance=depot)
        if form.is_valid():
            form.save()
            messages.success(request, "Dépôt modifié avec succès !")
            return redirect('liste_depots')
    else:
        form = DechetForm(instance=depot)

    return render(request, 'collecte/modifier_depot.html', {'form': form, 'depot': depot})


@login_required
def supprimer_depot(request, pk):
    """Suppression d'un dépôt."""
    depot = get_object_or_404(Dechet, pk=pk)
    if request.method == 'POST':
        depot.delete()
        messages.success(request, "Dépôt supprimé.")
        return redirect('liste_depots')
    return render(request, 'collecte/confirmer_suppression.html', {'depot': depot})


@login_required
def liste_sites(request):
    """Liste des sites de collecte avec tonnage."""
    sites = SiteCollecte.objects.annotate(
        total_kg=Sum('dechet__quantite'),
        nb_depots=Count('dechet')
    ).order_by('nom_site')
    return render(request, 'collecte/liste_sites.html', {'sites': sites})
###############################################


@login_required
def liste_notification(request):

    notification=Notification.objects.all()
    
    return render(request, 'collecte/liste_notifications.html', {'notification':notification})


@login_required
def ajouter_notification(request):
    """Formulaire d'ajout ."""
    if request.method == 'POST':
        form = NotificationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "notificationenregistré avec succès !")
            return redirect('liste_notification')
    else:
        form = NotificationForm()

    return render(request, 'collecte/notifications_add.html', {'form': form})


@login_required
def modifier_notification(request, pk=None):
    if pk is None:
     return redirect('liste_notification')

    """Modification d'un dépôt existant."""
    notification = get_object_or_404(Notification, pk=pk)
    if request.method == 'POST':
        form = NotificationForm(request.POST, instance=notification)
        if form.is_valid():
            form.save()
            messages.success(request, "notification modifié avec succès !")
            return redirect('liste_notification')
    else:
        form = NotificationForm(instance=notification)

    return render(request, 'collecte/notifications_edit.html', {'form': form, 'notification': notification})


@login_required
def supprimer_notification(request, pk=None):
    if pk is None:
     return redirect('liste_notification')
    """Suppression."""
    notification = get_object_or_404(Notification, pk=pk)
    if request.method == 'POST':
        notification.delete()
        messages.success(request, "Dépôt supprimé.")
        return redirect('liste_notification')
    return render(request, 'collecte/notifications_delete.html', {'notification': notification})



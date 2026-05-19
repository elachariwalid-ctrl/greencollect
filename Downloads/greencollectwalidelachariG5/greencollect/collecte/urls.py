from django.urls import path
from . import views

urlpatterns = [
    path('', views.tableau_de_bord, name='tableau_de_bord'),
    path('depots/', views.liste_depots, name='liste_depots'),
    path('depots/ajouter/', views.ajouter_depot, name='ajouter_depot'),
    path('depots/<int:pk>/modifier/', views.modifier_depot, name='modifier_depot'),
    path('depots/<int:pk>/supprimer/', views.supprimer_depot, name='supprimer_depot'),
    path('sites/', views.liste_sites, name='liste_sites'),
    path('notifications/', views.liste_notification, name='liste_notification'),
    path('notifications/ajouter/', views.ajouter_notification, name='ajouter_notification'),
    path('notifications/<int:pk>/modifier/', views.modifier_notification, name='modifier_notification'),
    path('notifications/<int:pk>/supprimer/', views.supprimer_notification, name='supprimer_notification'),
]

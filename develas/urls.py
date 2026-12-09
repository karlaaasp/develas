from django.contrib import admin 

from django.urls import path 

 

from vagas import views 

 

urlpatterns = [ 

    path("admin/", admin.site.urls), 

    path("", views.home, name="home"), 

    path("sobre/", views.sobre, name="sobre"), 

    path("vagas/", views.mural, name="mural"), 

    path("vagas/<int:vaga_id>/", views.detalhe, name="detalhe"), 

    path("mentoras/", views.mentoras, name="mentoras"), 

    path("revista/", views.revista, name="revista"),

    path("revista/<int:materia_id>/", views.detalhe_materia, name="detalhe_materia"),

    path("contato/", views.contato, name="contato"), 

] 
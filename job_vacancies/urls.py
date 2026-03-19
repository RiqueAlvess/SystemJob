# job_vacancies/urls.py
from django.urls import path
from . import views

app_name = "job_vacancies"

urlpatterns = [
    path("minhas-vagas/", views.MinhasVagasListView.as_view(), name="minhas_vagas"),
    path("nova/", views.VagaCreateView.as_view(), name="vaga_create"),
    path("<int:pk>/", views.VagaDetailView.as_view(), name="vaga_detail"),
    path("<int:pk>/submeter/", views.VagaSubmeterAprovacaoView.as_view(), name="vaga_submeter"),
    path("<int:pk>/publicar/", views.VagaPublicarView.as_view(), name="vaga_publicar"),
]
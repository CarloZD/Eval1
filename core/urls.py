from django.urls import path
from django.shortcuts import redirect
from . import views

urlpatterns = [
    path("", lambda request: redirect("estudiante_list")),  # 👈 redirige al listado de estudiantes
    path("estudiantes/", views.EstudianteListView.as_view(), name="estudiante_list"),
    path("estudiantes/add/", views.EstudianteCreateView.as_view(), name="estudiante_add"),
    path("estudiantes/<int:pk>/edit/", views.EstudianteUpdateView.as_view(), name="estudiante_edit"),
    path("estudiantes/<int:pk>/delete/", views.EstudianteDeleteView.as_view(), name="estudiante_delete"),

    path("cursos/", views.CursoListView.as_view(), name="curso_list"),
    path("cursos/add/", views.CursoCreateView.as_view(), name="curso_add"),
    path("cursos/<int:pk>/edit/", views.CursoUpdateView.as_view(), name="curso_edit"),
    path("cursos/<int:pk>/delete/", views.CursoDeleteView.as_view(), name="curso_delete"),
]

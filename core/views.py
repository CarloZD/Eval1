from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Estudiante, Curso
from django.shortcuts import render

def home(request):
    return render(request, "home.html")

class EstudianteListView(ListView):
    model = Estudiante
    template_name = "core/estudiante_list.html"

class EstudianteCreateView(CreateView):
    model = Estudiante
    fields = ["nombre", "email", "edad"]
    template_name = "core/form.html"
    success_url = reverse_lazy("estudiante_list")

class EstudianteUpdateView(UpdateView):
    model = Estudiante
    fields = ["nombre", "email", "edad"]
    template_name = "core/form.html"
    success_url = reverse_lazy("estudiante_list")

class EstudianteDeleteView(DeleteView):
    model = Estudiante
    template_name = "core/confirm_delete.html"
    success_url = reverse_lazy("estudiante_list")


class CursoListView(ListView):
    model = Curso
    template_name = "core/curso_list.html"

class CursoCreateView(CreateView):
    model = Curso
    fields = ["nombre", "duracion"]
    template_name = "core/form.html"
    success_url = reverse_lazy("curso_list")

class CursoUpdateView(UpdateView):
    model = Curso
    fields = ["nombre", "duracion"]
    template_name = "core/form.html"
    success_url = reverse_lazy("curso_list")

class CursoDeleteView(DeleteView):
    model = Curso
    template_name = "core/confirm_delete.html"
    success_url = reverse_lazy("curso_list")

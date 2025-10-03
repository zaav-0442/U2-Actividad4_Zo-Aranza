from django.shortcuts import render

# Create your views here.
def index(request):
    empleados = [
        {"nombre": "Alice Johnson", "puesto": "Gerente de Proyectos"},
        {"nombre": "Bob Williams", "puesto": "Desarrollador Senior"},
        {"nombre": "Charlie Brown", "puesto": "Analista de Negocios"},
    ]
    return render(request, 'index.html', {'empleados' : empleados})
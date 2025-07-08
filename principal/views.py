from django.shortcuts import render, redirect
from .forms import CasoForm, LinkForm, HorarioForm, ContactoForm, RespuestaForm
from .models import Caso, Link, Horario, Contacto, Respuesta

def index(request):
    return render(request, 'principal/index.html')

def agregar_caso(request):
    if request.method == 'POST':
        form = CasoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ver_casos')
    else:
        form = CasoForm()
    return render(request, 'principal/agregar_caso.html', {'form': form})

def ver_casos(request):
    casos = Caso.objects.all()
    return render(request, 'principal/ver_casos.html', {'casos': casos})

def agregar_link(request):
    if request.method == 'POST':
        form = LinkForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ver_links')
    else:
        form = LinkForm()
    return render(request, 'principal/agregar_link.html', {'form': form})

def ver_links(request):
    links = Link.objects.all()
    return render(request, 'principal/ver_links.html', {'links': links})

def subir_horario(request):
    if request.method == 'POST':
        form = HorarioForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('ver_horario')
    else:
        form = HorarioForm()
    return render(request, 'principal/subir_horario.html', {'form': form})

def ver_horario(request):
    horarios = Horario.objects.all()
    return render(request, 'principal/ver_horario.html', {'horarios': horarios})

def calendario(request):
    return render(request, 'principal/calendario.html')

# ✅ NUEVAS VISTAS: Contactos y Respuestas

def subir_contacto(request):
    if request.method == 'POST':
        form = ContactoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ver_contactos')
    else:
        form = ContactoForm()
    return render(request, 'principal/subir_contacto.html', {'form': form})

def ver_contactos(request):
    contactos = Contacto.objects.all()
    return render(request, 'principal/ver_contactos.html', {'contactos': contactos})

def subir_respuesta(request):
    if request.method == 'POST':
        form = RespuestaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ver_respuestas')
    else:
        form = RespuestaForm()
    return render(request, 'principal/subir_respuesta.html', {'form': form})

def ver_respuestas(request):
    respuestas = Respuesta.objects.all()
    return render(request, 'principal/ver_respuestas.html', {'respuestas': respuestas})

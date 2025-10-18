from django.shortcuts import render

def inicio(request):
    # Podés pasar datos al HTML si querés
    contexto = {"titulo": "Inicio", "mensaje": "Bienvenido a mi proyecto Django en Codespaces 🎉"}
    return render(request, 'inicio.html', contexto)

def hola(request):
    contexto = {"titulo": "Saludo", "mensaje": "¡Hola desde Django en Codespaces! 👋"}
    return render(request, 'hola.html', contexto)


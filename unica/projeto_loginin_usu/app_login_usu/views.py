from django.shortcuts import render
from .models import Usuario

def home(request):
    return render(request, 'usuarios/home.html')

def usuario(request):
    # salvar os dados da URL no banco
    nome = request.POST.get("nome")
    idade = request.POST.get("idade")

    usuarios = {
        'usuarios': Usuario.objects.all()
    }

    return render(request, 'usuarios/usuarios.html', usuarios)

from django.shortcuts import render, get_object_or_404
from motorartigos.models import Autor, Artigo, EixoTecnologia

def index(request):
    artigos = Artigo.objects.all()
    eixos = EixoTecnologia.objects.all()
    return render(request, 'motorartigos/index.html', {
        "artigos": artigos,
        "eixos": eixos,
    })

def artigo(request, id):
    artigo = get_object_or_404(Artigo, id=id)
    return render(request, 'motorartigos/artigo.html', {"artigo": artigo})
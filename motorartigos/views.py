from django.shortcuts import render, get_object_or_404
from motorartigos.models import Autor, Artigo, EixoTecnologia

def index(request):
    eixos = EixoTecnologia.objects.all()
    artigos = Artigo.objects.all()

    # Filtro por eixo
    eixo_id = request.GET.get('eixo')
    if eixo_id:
        artigos = artigos.filter(id_fk_eixo__id=eixo_id)

    # Pesquisa por texto
    pesquisa = request.GET.get('pesquisa', '')
    if pesquisa:
        artigos = artigos.filter(texto__icontains=pesquisa)

    return render(request, 'motorartigos/index.html', {
        "artigos": artigos,
        "eixos": eixos,
        "eixo_selecionado": eixo_id,
        "pesquisa": pesquisa,
    })

def artigo(request, id):
    artigo = get_object_or_404(Artigo, id=id)
    return render(request, 'motorartigos/artigo.html', {"artigo": artigo})
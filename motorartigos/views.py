from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from motorartigos.models import Autor, Artigo, EixoTecnologia

def index(request):
    artigos = Artigo.objects.filter(publicada=True).order_by('-data_publicacao')

    eixo_id = request.GET.get('eixo')
    pesquisa = request.GET.get('pesquisa')

    if eixo_id:
        artigos = artigos.filter(id_fk_eixo_id=eixo_id)

    if pesquisa:
        artigos = artigos.filter(
            Q(texto__icontains=pesquisa) |
            Q(id_fk_autor__nome__icontains=pesquisa) |
            Q(id_fk_eixo__nome__icontains=pesquisa)
        )

    eixos = EixoTecnologia.objects.all()

    return render(request, 'motorartigos/index.html', {
        'artigos': artigos,
        'eixos': eixos,
        'eixo_selecionado': eixo_id,
        'pesquisa': pesquisa,
    })


def artigo(request, id):
    artigo = get_object_or_404(Artigo, id=id)
    return render(request, 'motorartigos/artigo.html', {'artigo': artigo})
from django.shortcuts import render

#from django.http import HttpResponse

from motorartigos.models import Autor
def index(request):
    #return HttpResponse('<h1>Oi</h1>')
    #estrutura de dados em Python [listas], (tupla), {dicionario}
    '''autores = {
    1:{"nome":"Greiciele Bonina",
    "biografia":"Influencer",
    "email":"gregrebonia@hotmail.com",
    },
    2:{"nome":"Hylmer Vicente",
    "biografia":"Hacker",
    "email":"vicente@hotmail.com",
    }}'''

    autores = Autor.objects.all()
    return render(request,'motorartigos/index.html',{"autores":autores})



def artigo(request):
    return render(request,'motorartigos/artigo.html')



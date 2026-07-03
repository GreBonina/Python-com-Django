from django.db import models
from tinymce.models import HTMLField

# Create your models here.

class Autor(models.Model):
    #atributo id é automatico
    nome = models.CharField(max_length=100)
    biografia = models.TextField()
    email = models.EmailField()

    def __str__(self):
        return self.nome
    class Meta:
        db_table = 'autor'

class EixoTecnologia(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome
    class Meta: 
        db_table = 'eixotecnologia'

class Artigo(models.Model):
    texto = HTMLField()
    data_publicacao = models.DateTimeField(auto_now_add=True)
    id_fk_eixo = models.ForeignKey(
        EixoTecnologia,
        on_delete=models.CASCADE,
        db_column='id_fk_eixo'
    )

    foto = models.ImageField(upload_to="%Y/%m/%d/", blank=True)
    publicada = models.BooleanField(default=False)
    TAG_NIVEL = [
    ("B", "Básico"),
    ("I", "Intermediário"),
    ("A", "Avançado"),

]

    nivel = models.CharField(
    max_length=1,
    choices = TAG_NIVEL,
    default= 'B',
    verbose_name= 'Nível'

)
    id_fk_autor = models.ForeignKey(
        Autor,
        on_delete=models.CASCADE,
        db_column='id_fk_autor'
    )

    def __str__(self):
        return f"Artigo {self.id} - {self.data_publicacao}"
    
    class Meta:
        db_table = 'artigo'


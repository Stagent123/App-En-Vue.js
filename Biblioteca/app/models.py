from django.db import models
from Usuarios.models import Usuario

# Create your models here.

class Generos(models.Model):
    nombre = models.CharField(max_length=50)

class Libros(models.Model):
    genero = models.ManyToManyField(Generos,through='Libro_Genero',related_name='libros',blank=True)
    editorial = models.CharField()
    version = models.CharField()
    autor = models.CharField()
    paginas = models.IntegerField()
    titulo = models.CharField()
    portada = models.ImageField()
    sinopsis = models.TextField()


class Inventario(models.Model):
    id_libro = models.ForeignKey(Libros, on_delete=models.CASCADE)
    valor = models.IntegerField()
    disponible_prestamo = models.BooleanField()
    disponible_compra= models.BooleanField()

class Prestamos(models.Model):
    id_libro = models.ForeignKey(Libros, on_delete=models.CASCADE)
    id_usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    fecha_inicial = models.DateField()
    fecha_regreso = models.DateField()
    fecha_maxima = models.DateField()
    regresado = models.BooleanField()


class Libro_Genero(models.Model):
    libro = models.ForeignKey(Libros,on_delete=models.CASCADE)
    genero = models.ForeignKey(Generos,on_delete=models.CASCADE)
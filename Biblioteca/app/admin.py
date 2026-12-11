from django.contrib import admin
from app.models import Generos,Libro_Genero,Libros,Inventario,Prestamos

admin.site.register(Inventario)
admin.site.register(Libros)
admin.site.register(Generos)
admin.site.register(Libro_Genero)
admin.site.register(Prestamos)
# Register your models here.

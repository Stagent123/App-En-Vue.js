from django_filters import rest_framework as filters
from .models import Libros,Prestamos,Inventario

class LibroFilter(filters.FilterSet):
    Genero = filters.CharFilter(field_name='Generos__nombre', lookup_expr='icontains',distinct=True)
    Editorial = filters.CharFilter(field_name='editorial',lookup_expr='iexact`')
    Autor = filters.CharFilter(field_name='autor',lookup_expr='iexact')
    Titulo = filters.CharFilter(field_name='titulo',lookup_expr='icontains',distinct=True)
    
    class Meta:
        model = Libros
        fields = ['Genero','Editorial','Autor','Titulo']

class PrestamosFilter(filters.FilterSet):
    Usuario = filters.CharFilter(field_name='Usuario__email',lookup_expr='iexact')
    Libro = filters.CharFilter(field_name='Libro__titulo',lookup_expr='icontains',distinct=True)
    Regresado = filters.BooleanFilter(field_name='regresado')

    class Meta:
        model = Prestamos
        fields = ['Usuario','Libro','Regresado']

class InventarioFilter(filters.FilterSet):
    DisponiblePrestamo = filters.BooleanFilter(field_name='disponible_prestamo')
    DisponibleCompra = filters.BooleanFilter(field_name='disponible_compra')

    class Meta: 
        model = Inventario
        fields = ['DisponiblePrestamo','DisponibleCompra']
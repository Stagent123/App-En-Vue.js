from django_filters import rest_framework as filters
from .models import Libros
class LibroFilter(filters.FilterSet):
    Genero = filters.CharFilter(field_name='generos__nombre', lookup_expr='icontains')

    class Meta:
        model = Libros
        fields = ['Genero']
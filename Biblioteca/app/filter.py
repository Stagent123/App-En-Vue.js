from django_filters import rest_framework as filters

class LibroFilter(filters.FilterSet):
    Genero = filters.CharFilter(field_name='generos__nombre', lookup_expr='icontains')
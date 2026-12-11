from django_filters import rest_framework as filters
from .models import Usuario

class UsuarioFilter(filters.FilterSet):
    Rol = filters.CharFilter(field_name='rol',lookup_expr='exact')
    Email = filters.CharFilter(field_name='email',lookup_expr='iexact')
    Prestamos = filters.BooleanFilter(field_name='prestamos')

    class Meta:
        model = Usuario
        fields = ['Rol','Email','Prestamos']
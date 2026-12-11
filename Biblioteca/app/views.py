from app.models import Inventario,Libros,Prestamos,Generos,Libro_Genero
from app.serializers import InventarioSerializer,LibrosSerializer,PrestamoSerializer,GeneroSerializer,ListaGeneroSerializer
from django.shortcuts import render
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from Usuarios.permissions import InventarioPermission, permissions
from .filter import LibroFilter,PrestamosFilter,InventarioFilter

class InventarioViewSet (viewsets.ModelViewSet):
    queryset = Inventario.objects.all()
    serializer_class = InventarioSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = InventarioFilter
    permission_classes = [permissions.IsAuthenticated, InventarioPermission]

class LibrosViewSet (viewsets.ModelViewSet):
    queryset = Libros.objects.all()
    serializer_class = LibrosSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = LibroFilter

    permission_classes = [permissions.IsAuthenticated, InventarioPermission]

class PrestamoViewSet (viewsets.ModelViewSet):
    queryset= Prestamos.objects.all()
    serializer_class = PrestamoSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = PrestamosFilter
    permission_classes = [permissions.IsAuthenticated, InventarioPermission]

class GeneroViewSet(viewsets.ModelViewSet):
    queryset = Generos.objects.all()
    serializer_class = GeneroSerializer
    permission_classes = [permissions.IsAuthenticated, InventarioPermission]

class LibroGeneroViewSet(viewsets.ModelViewSet):
    queryset = Libro_Genero.objects.all()
    serializer_class = ListaGeneroSerializer
    permission_classes = [permissions.IsAuthenticated, InventarioPermission]
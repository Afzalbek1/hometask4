from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import Brand, Car
from .serializers import BrandSerializer, CarSerializer


class BrandListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return Brand.objects.all()

    def get_serializer_class(self):
        return BrandSerializer


class BrandDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    lookup_field = 'id'
    lookup_url_kwarg = 'id'

    def get_queryset(self):
        return Brand.objects.all()

    def get_serializer_class(self):
        return BrandSerializer

    def get_object(self):
        return super().get_object()


class CarListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return Car.objects.all()

    def get_serializer_class(self):
        return CarSerializer


class CarDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    lookup_field = 'id'
    lookup_url_kwarg = 'id'

    def get_queryset(self):
        return Car.objects.all()

    def get_serializer_class(self):
        return CarSerializer

    def get_object(self):
        return super().get_object()

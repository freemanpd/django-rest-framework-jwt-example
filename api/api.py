from django.shortcuts import render
from rest_framework import viewsets, permissions
from .models import Movie
from .serializers import MovieSerializer
# from rest_framework.response import Response

# Viewset
class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.order_by("pk")
    serializer_class = MovieSerializer

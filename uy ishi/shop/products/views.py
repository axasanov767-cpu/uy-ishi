from django.shortcuts import render

# Create your views here.

from rest_framework import viewsets
from .models import Product
from .serializers import ProductSerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

from django.shortcuts import render

def home(request):
    return render(request, 'home.html')  # templates/shop/home.html bo'lsa 'home.html' yetarli

# shop/views.py
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')  # templates ichidagi home.html ni chaqiramiz

# shop/products/serializers.py
from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

from django.shortcuts import render
from .models import Product

def home(request):
    products = Product.objects.all()
    return render(request, 'home.html', {'products': products})



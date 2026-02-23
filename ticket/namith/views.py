from django.shortcuts import render,redirect
from .models import Namith
# Create your views here.
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializers import NamithSerializer
from rest_framework.pagination import PageNumberPagination
from django.contrib.auth import authenticate
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes
from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator
from django.core.cache import cache
import time
@api_view(['GET', 'POST']) # decorator
@cache_page(100)
@permission_classes([IsAuthenticated])
def namith_list(request):
    
    if request.method == 'GET':
        namiths = Namith.objects.all()
        ordering = request.query_params.get('ordering')
        title = request.query_params.get('title')
        category = request.query_params.get('category')
        if ordering:
            namiths = namiths.order_by(ordering)
        if title:
            namiths = namiths.filter(title__icontains=title)
        if category:
            namiths = namiths.filter(category__icontains=category)
        paginator = PageNumberPagination()
        paginator.page_size = 2
        paginated_namiths = paginator.paginate_queryset(namiths, request)
        serializer = NamithSerializer(paginated_namiths, many=True)
        return paginator.get_paginated_response(serializer.data)
    if request.method == 'POST':
        serializer = NamithSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
@api_view(['GET', 'PUT', 'DELETE', 'PATCH'])
@cache_page(100)
@permission_classes([IsAuthenticated])
def namith_detail(request, id):
    try:
        namith = Namith.objects.get(id=id)
    except Namith.DoesNotExist:
        return Response({'error': 'Namith not found'}, status=404)
    if request.method == 'GET':
        serializer = NamithSerializer(namith)
        return Response(serializer.data)
    if request.method == 'PUT':
        serializer = NamithSerializer(namith, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    if request.method == 'DELETE':
        namith.delete()
        return Response(status=204)
    if request.method == 'PATCH':
        serializer = NamithSerializer(namith, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
def index(request):
    start = time.time()
    data = cache.get('index_data')
    if not data:
        source = "DB HIT 🔴"
        data = list(Namith.objects.values())
        cache.set('index_data', data, timeout=60)
    else:
        source = "REDIS HIT ⚡"
    end = time.time()
    duration = (end - start) * 1000  # ms
    print(f"{source} | Time: {duration:.2f} ms")
    return render(request, 'namith/index.html', {'namiths': data, 'source': source, 'time': f"{duration:.2f} ms"})
def detail(request, id):
    item = Namith.objects.get(id=id)
    return render(request, 'namith/detail.html', {'item': item})
def edit(request, id):
    item = Namith.objects.get(id=id)
    if request.method == 'POST':
        item.title = request.POST.get('title')
        item.category = request.POST.get('category')
        item.save()
        return redirect('home')
    return render(request, 'namith/edit.html', {'item': item})
def delete(request, id):
    item = Namith.objects.get(id=id)
    if request.method == 'POST':
        item.delete()
        return redirect('home')
    return render(request, 'namith/delete.html', {'item': item})
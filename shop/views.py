from django.shortcuts import render, get_object_or_404
from .models import Category, Product

def index(request):
    categories = Category.objects.all()
    cat_id = request.GET.get('category')
    products = Product.objects.filter(category_id=cat_id) if cat_id else Product.objects.all()
    return render(request, 'shop/index.html', {'categories': categories, 'products': products, 'cat_id': cat_id})

def detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'shop/detail.html', {'product': product})
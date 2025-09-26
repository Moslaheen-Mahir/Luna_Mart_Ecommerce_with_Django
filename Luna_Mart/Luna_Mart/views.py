# mainapp/views.py (where index.html belongs)
from django.shortcuts import render
from store.models import Product

def home(request):
    products = Product.objects.all()[:8]   # limit popular products, for example
    context = {
        'product': products   # this matches your {% for item in product %} loop
    }
    return render(request, 'index.html', context)

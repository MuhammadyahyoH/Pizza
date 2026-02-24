from django.shortcuts import render
from .models import Products, Category


# def home(request):
#     products = Products.objects.all()
#     categories = Category.objects.all()
#
#     context = {
#         'products': products,
#         'categories': categories,
#     }
#     return render(request, 'index.html', context)

# ============================================
# STEP 1: UPDATE products/views.py
# ============================================

from django.shortcuts import render
from .models import Products, Category

from django.shortcuts import render
from .models import Products, Category


def home(request):
    # Get all products and categories
    products = Products.objects.all()
    categories = Category.objects.all()

    # Get products grouped by category for menu section
    products_by_category = {}
    for category in categories:
        category_products = Products.objects.filter(category=category)
        if category_products.exists():
            products_by_category[category] = category_products

    context = {
        'products': products,  # All products for carousel and gallery
        'categories': categories,  # All categories
        'products_by_category': products_by_category,  # Products grouped by category for menu
    }

    return render(request, 'index.html', context)
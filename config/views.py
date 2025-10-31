from django.shortcuts import render
from products.models import Product
from catigoriy.models import Category
from orders.models import Order

def index(request):
    category_id = request.GET.get('catigoriy')
    categories = Category.objects.all()
    products = Product.objects.all()

    selected_category = None
    if category_id and category_id.isdigit():
        selected_category = Category.objects.filter(id=category_id).first()
        if selected_category:
            products = products.filter(category=selected_category)

    return render(request, 'index.html', {
        'catigoriy': categories,
        'products': products,
        'selected_category': selected_category
    })


def orders_view(request):
    orders = Order.objects.select_related('product').all()
    products = Product.objects.all()

    if request.method == 'POST':
        product_id = request.POST.get('product')
        quantity = request.POST.get('quantity')
        if product_id and quantity:
            Order.objects.create(product_id=product_id, quantity=quantity)

    return render(request, 'orders.html', {
        'orders': orders,
        'products': products
    })


def order_details(request):
    orders = Order.objects.select_related('product').all()
    return render(request, 'order_datails.html', {'orders': orders})

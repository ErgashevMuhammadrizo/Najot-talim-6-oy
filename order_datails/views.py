from django.shortcuts import render
from products.models import Product
from catigoriy.models import Category
from orders.models import Order

def order_datails(request):
    # Get selected category filter
    category_id = request.GET.get('category')
    selected_category = None
    
    # Base querysets
    categories = Category.objects.all()
    products = Product.objects.all()
    
    # Apply category filter if selected
    if category_id and category_id.isdigit():
        selected_category = Category.objects.filter(id=category_id).first()
        if selected_category:
            products = products.filter(category=selected_category)
    
    context = {
        'categories': categories,
        'products': products,
        'selected_category': selected_category,
    }
    return render(request, 'order_datails.html', context)

from django.shortcuts import render, redirect, get_object_or_404
from orders.models import Order
from products.models import Product

def orders_view(request):
    products = Product.objects.all()

    if request.method == 'POST':
        product_id = request.POST.get('product')
        quantity = request.POST.get('quantity')
        if product_id and quantity:
            product = Product.objects.get(id=product_id)
            Order.objects.create(product=product, quantity=quantity)
            return redirect('orders')

    orders = Order.objects.select_related('product').all().order_by('-order_date')
    return render(request, 'orders.html', {'products': products, 'orders': orders})

def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'order_details.html', {'order': order})

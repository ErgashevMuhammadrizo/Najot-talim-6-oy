from django.shortcuts import render, redirect, get_object_or_404
from .models import Order
from products.models import Product
from .forms import OrderForm

def orders_view(request):
    products = Product.objects.all()
    orders = Order.objects.all()

    if request.method == 'POST':
        product_id = request.POST.get('product')
        quantity = request.POST.get('quantity')

        product = get_object_or_404(Product, id=product_id)
        Order.objects.create(product=product, quantity=quantity)
        return redirect('orders')

    return render(request, 'orders.html', {'products': products, 'orders': orders})


def delete_order_view(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    order.delete()
    return redirect('orders')


def order_details_view(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'order_details.html', {'order': order})

def update_order_view(request, id):
    order = get_object_or_404(Order, id=id)
    form = OrderForm(request.POST or None, request.FILES or None, instance=order)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('orders')  # shu URL nomi sizda mavjud bo‘lishi kerak

    context = {
        'form': form,
        'order': order
    }
    return render(request, 'order_update.html', context)
from django.shortcuts import get_object_or_404, render, redirect
from .models import Product
from suplire.models import Supplier
from catigoriy.models import Category
from .forms import ProductForm
from django.db.models import Q

def products_view(request):
    suppliers = Supplier.objects.all()
    categories = Category.objects.all()
    products = Product.objects.all().select_related('supplier', 'category')

    # 🔍 Filtering (GET request)
    q = request.GET.get('q')
    supplier_id = request.GET.get('supplier')
    category_id = request.GET.get('category')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    discontinued = request.GET.get('discontinued')

    if q:
        products = products.filter(product_name__icontains=q)
    if supplier_id:
        products = products.filter(supplier_id=supplier_id)
    if category_id:
        products = products.filter(category_id=category_id)
    if min_price:
        products = products.filter(unit_price__gte=min_price)
    if max_price:
        products = products.filter(unit_price__lte=max_price)
    if discontinued:
        products = products.filter(discontinued=True)

    # ➕ Add product (POST request)
    if request.method == 'POST':
        name = request.POST.get('name')
        supplier_id = request.POST.get('supplier')
        category_id = request.POST.get('category')
        price = request.POST.get('price')

        if name and supplier_id and category_id and price:
            Product.objects.create(
                product_name=name,
                supplier_id=supplier_id,
                category_id=category_id,
                unit_price=price,
                units_in_stock=0,
                units_on_order=0,
                reorder_level=0,
            )
            return redirect('products')

    context = {
        'products': products,
        'suppliers': suppliers,
        'categories': categories,
    }
    return render(request, 'products.html', context)

def delete_product_view(request, id):
    product = get_object_or_404(Product, id=id)
    product.delete()
    return redirect('products')


def update_product_view(request, id):
    product = get_object_or_404(Product, id=id)
    form = ProductForm(request.POST or None, instance=product)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('products')

    return render(request, 'update.html', {'form': form, 'product': product})

from django.shortcuts import get_object_or_404, render, redirect
from .models import Supplier
from .form import SupplierForm

def suppliers_view(request):
    suppliers = Supplier.objects.all().order_by('-id')

    if request.method == 'POST':
        form = SupplierForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('suppliers')  # ✅ nomlar bilan mos
    else:
        form = SupplierForm()

    context = {
        'form': form,
        'suppliers': suppliers
    }
    return render(request, 'suplire.html', context)


def delete_suplire_view(request, id):
    supplier = get_object_or_404(Supplier, id=id)
    supplier.delete()
    return redirect('suppliers')  # ✅ shu joyda `suplire` emas, `suppliers` bo'lishi kerak

def update_supplire_view(request, id):
    suplire = get_object_or_404(Supplier, id=id)
    form = SupplierForm(request.POST or None, request.FILES or None, instance=suplire)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('suppliers')  # shu URL nomi sizda mavjud bo‘lishi kerak

    context = {
        'form': form,
        'suplire': Supplier
    }
    return render(request, 'suplire_update.html', context)
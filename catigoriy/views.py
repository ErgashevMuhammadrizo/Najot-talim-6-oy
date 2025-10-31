from django.shortcuts import render, redirect , get_object_or_404
from .models import Category
from .form import CategoryForm
from django.db.models import Q

def categories_view(request):
    categories = Category.objects.all().order_by('-id')

    # 🔎 Filtering (GET)
    q = request.GET.get('q')
    desc = request.GET.get('desc')
    has_picture = request.GET.get('has_picture')

    if q:
        categories = categories.filter(category_name__icontains=q)
    if desc:
        categories = categories.filter(description__icontains=desc)
    if has_picture:
        categories = categories.exclude(picture='')

    # ➕ Adding category (POST)
    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('categories')
    else:
        form = CategoryForm()

    context = {
        'categories': categories,
        'form': form,
    }
    return render(request, 'catigoriy.html', context)

def delete_category_view(request, id):
    category = get_object_or_404(Category, id=id)
    category.delete()
    return redirect('categories')

def update_category_view(request, id):
    category = get_object_or_404(Category, id=id)
    form = CategoryForm(request.POST or None, request.FILES or None, instance=category)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('categories')  # shu URL nomi sizda mavjud bo‘lishi kerak

    context = {
        'form': form,
        'category': category
    }
    return render(request, 'category_update.html', context)
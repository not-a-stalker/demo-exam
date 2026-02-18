from email.policy import HTTP

from django.contrib import messages
from django.db.models import Q, ProtectedError
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.templatetags.static import static
from django.views.decorators.http import require_http_methods

from products.models import Product, Supplier
from products.forms import ProductForm


@require_http_methods(['GET'])
def product_list(request):
    products = Product.objects.select_related('category', 'producer', 'supplier', 'unit')

    search = request.GET.get('search', '').strip()
    sort = request.GET.get('sort', '').strip()
    supplier_id = int(request.GET.get('supplier', '0'))

    if search:
        products = products.filter(
            Q(name__icontains=search) |
            Q(article__icontains=search) |
            Q(description__icontains=search) |
            Q(producer__name__icontains=search) |
            Q(supplier__name__icontains=search) |
            Q(category__name__icontains=search)
        )

    if sort == 'asc':
        products = products.order_by('store_amount')
    elif sort == 'desc':
        products = products.order_by('-store_amount')

    if supplier_id:
        products = products.filter(supplier_id=supplier_id)

    for p in products:
        p.final_price = p.price * (100 - p.discount) / 100

        if p.image:
            p.img_url = p.image.url
        else:
            p.img_url = static('photo_placeholder.png')

    return render(request, 'product_list.html', context={
        'search': search,
        'sort': sort,
        'products': products,
        'supplier_id': supplier_id,
        'suppliers': Supplier.objects.all(),
    })


@require_http_methods(['GET', 'POST'])
def product_create(request):
    if request.session.get('role') != 'Администратор':
        return HttpResponse('Доступ запрещён')

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Товар успешно добавлен!')
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'product_create.html', context={
        'form': form,
    })


@require_http_methods(['GET', 'POST'])
def product_edit(request, id):
    if request.session.get('role') != 'Администратор':
        return HttpResponse('Доступ запрещён')

    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Информация о товаре успешно обновлена!')
            product = get_object_or_404(Product, id=id)
            form = ProductForm(instance=product)
            return render(request, 'product_edit.html', context={
                'form': form,
                'product': product,
            })
    else:
        form = ProductForm(instance=product)

    return render(request, 'product_edit.html', context={
        'form': form,
        'product': product,
    })


@require_http_methods(['POST'])
def product_delete(request, id):
    if request.session.get('role') != 'Администратор':
        return HttpResponse('Доступ запрещён')

    product = get_object_or_404(Product, id=id)
    name = product.name

    try:
        product.delete()
        messages.success(request, f'Товар "{name}" был успешно удалён!')
        return redirect('product_list')
    except ProtectedError as e:
        messages.error(request, 'Не удалось удалить товар, т.к. он уже добавлен в заказ.')
        return redirect('product_edit', id)

from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods

from users.models import User


@require_http_methods(['GET', 'POST'])
def login(request):
    if request.method == 'GET':
        if request.session.get('is_auth'):
            return redirect('product_list')
        return render(request, 'login.html')

    login = request.POST.get('login')
    password = request.POST.get('password')

    try:
        user = User.objects.select_related('role').get(login=login, password=password)
    except User.DoesNotExist:
        return render(request, 'login.html', context={
            'login': login,
            'password': password,
            'error': 'Неверные логин или пароль',
        })

    request.session['is_auth'] = True
    request.session['user_name'] = user.full_name
    request.session['role'] = user.role.name

    return redirect('product_list')

@require_http_methods(['GET'])
def logout(request):
    request.session.flush()
    return redirect('login')

from django.db import models

from products.models import Product
from users.models import User


class PickupPoint(models.Model):
    address = models.CharField(max_length=255)

    def __str__(self):
        return self.address

    class Meta:
        db_table = 'pickup_points'


class OrderStatus(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'order_statuses'


class Order(models.Model):
    order_date = models.DateField('Дата заказа')
    delivery_date = models.DateField('Дата доставки')
    code = models.IntegerField('Код для получения')
    pickup_point = models.ForeignKey(PickupPoint, on_delete=models.PROTECT, verbose_name='Адрес пункта выдачи')
    status = models.ForeignKey(OrderStatus, on_delete=models.PROTECT, verbose_name='Статус заказа')
    user = models.ForeignKey(User, on_delete=models.PROTECT, verbose_name='Авторизированный клиент')

    products = models.ManyToManyField(Product, through='OrderProduct', related_name='orders')

    class Meta:
        db_table = 'orders'


class OrderProduct(models.Model):
    product_amount = models.IntegerField('Количество')
    order = models.ForeignKey(Order, on_delete=models.CASCADE, verbose_name='Заказ')
    product = models.ForeignKey(Product, on_delete=models.PROTECT, verbose_name='Товар')

    class Meta:
        db_table = 'orders_products'

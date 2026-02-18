from django.db import models


class Unit(models.Model):
    value = models.CharField(max_length=100)

    def __str__(self):
        return self.value

    class Meta:
        db_table = 'units'


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'categories'


class Producer(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'producers'


class Supplier(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'suppliers'


class Product(models.Model):
    article = models.CharField('Артикул', max_length=50)
    name = models.CharField('Наименование товара', max_length=100)
    price = models.DecimalField('Цена', max_digits=20, decimal_places=2)
    discount = models.IntegerField('Скидка')
    store_amount = models.IntegerField('Количество на складе')
    description = models.TextField('Описание товара')
    unit = models.ForeignKey(Unit, on_delete=models.PROTECT, verbose_name='Единица измерения')
    supplier = models.ForeignKey(Supplier, on_delete=models.PROTECT, verbose_name='Поставщик')
    producer = models.ForeignKey(Producer, on_delete=models.PROTECT, verbose_name='Производитель')
    category = models.ForeignKey(Category, on_delete=models.PROTECT, verbose_name='категория товара')
    image = models.ImageField('Изображение', blank=True, null=True, upload_to='')

    def __str__(self):
        return self.article

    class Meta:
        db_table = 'products'

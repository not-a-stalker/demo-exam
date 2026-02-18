from django import forms
from django.core.files.images import get_image_dimensions

from products.models import Product, Supplier, Producer, Category, Unit


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = '__all__'
        widgets = {
            'description': forms.Textarea(),
        }

    def clean(self):
        clean_data = super().clean()
        price = clean_data.get('price')

        if price < 0:
            self.add_error('price', 'Цена товара не может быть отрицательной')

        discount = clean_data.get('discount')

        if discount < 0 or discount > 100:
            self.add_error('discount', 'Скидка стрём, сделай нормально')

        image = clean_data.get('image')
        if image:
            width, height = get_image_dimensions(image)
            if width > 300 or height > 200:
                self.add_error('image', 'Изображение слишком большое')
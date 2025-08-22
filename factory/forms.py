from django.forms import ModelForm, BooleanField
from django.core.exceptions import ValidationError

from factory.models import Product

class StyleFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance( field, BooleanField):
                field.widget.attrs['class'] = "form-check-input"
            else:
                field.widget.attrs['class'] = "form-control"


class FactoryForm(StyleFormMixin, ModelForm):
    class Meta:
        model = Product
        exclude = ("views_counter",)


    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price < 0:
            raise ValidationError ('Цена продукта не может быть отрицательной')
        return price
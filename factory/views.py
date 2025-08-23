from django.shortcuts import render
from django.core.exceptions import PermissionDenied
from django.http import HttpResponse
from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin



from factory.forms import FactoryForm
from factory.models import Product, Category
from factory.services import get_product_cache


def index(request):
    return render(request, "factory/index.html")


def contacts(request):
    if request.method == "POST":
        name = request.POST.get("name")
        message = request.POST.get("message")
        return HttpResponse("Данные отправлены.")
    return render(request, "factory/contacts.html")


class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    form_class = FactoryForm
    template_name = "factory/product_form.html"
    success_url = reverse_lazy("factory:products_list")

    def form_valid(self, form):
        self.object = form.save()
        user = self.request.user
        self.object.owner = user
        self.object.save()
        return super().form_valid(form)


class ProductListView(ListView):
    model = Product
    template_name = "factory/product_list.html"
    context_object_name = "products"

    def get_queryset(self):
        return get_product_cache()


class ProductDetailView(DetailView):
    model = Product
    template_name = "factory/product_detail.html"
    context_object_name = "product"

    def get_object(self, queryset=None):
        self.object = super().get_object(queryset)
        self.object.views_counter += 1
        self.object.save()
        return self.object


class ProductUpdateView(LoginRequiredMixin, UpdateView):
    model = Product
    form_class = FactoryForm
    template_name = "factory/product_form.html"
    success_url = reverse_lazy("factory:product_list")


    def get_form_class(self):
        user = self.request.user
        if user == self.object.owner:
            return FactoryForm
        raise PermissionDenied

    def get_success_url(self):
        return reverse("factory:product_detail", args=[self.kwargs.get("pk")])


class ProductDeleteView(LoginRequiredMixin, DeleteView):
    model = Product
    form_class = FactoryForm
    template_name = "factory/product_confirm_delete.html"
    success_url = reverse_lazy("factory:products_list")


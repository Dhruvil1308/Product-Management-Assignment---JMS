from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, View
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.contrib import messages
from django.db.models import Q, F

from .forms import ProductForm
from .models import Product, ProductImage

class ProductListView(ListView):
    model = Product
    template_name = 'products/product_list.html'
    context_object_name = 'products'
    ordering = ['-created_at']

    def get_queryset(self):
        queryset = super().get_queryset().prefetch_related('gallery_images')
        search_query = self.request.GET.get('q')
        category_filter = self.request.GET.get('category')
        
        if search_query:
            queryset = queryset.filter(
                Q(name__icontains=search_query) | 
                Q(description__icontains=search_query)
            )
        
        if category_filter and category_filter != 'All':
            queryset = queryset.filter(category=category_filter)
            
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_staff:
            context['total_products'] = Product.objects.count()
            context['low_stock_count'] = Product.objects.filter(stock__lte=F('stock_threshold')).count()
        
        context['categories'] = [c[0] for c in Product.CATEGORY_CHOICES]
        context['featured_products'] = Product.objects.filter(is_featured=True).prefetch_related('gallery_images')[:3]
        return context

class ProductDetailView(DetailView):
    model = Product
    template_name = 'products/product_detail.html'

    def get_queryset(self):
        return super().get_queryset().prefetch_related('gallery_images')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        product = context['product']
        gallery = []

        if product.image:
            gallery.append({
                'url': product.image.url,
                'alt': product.name,
                'is_cover': True,
                'id': 'cover'
            })

        for image in product.gallery_images.all():
            gallery.append({
                'url': image.image.url,
                'alt': image.alt_text or product.name,
                'is_cover': False,
                'id': f'gallery-{image.pk}'
            })

        context['image_gallery'] = gallery
        return context

class AdminRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    login_url = reverse_lazy('login')

    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.is_staff

class ProductFormMixin:
    form_class = ProductForm

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        instance = getattr(self, 'object', None)
        if instance and instance.pk:
            context['gallery_images'] = instance.gallery_images.all()
        return context

    def form_valid(self, form):
        response = super().form_valid(form)
        self._sync_gallery_images()
        return response

    def _sync_gallery_images(self):
        product = self.object
        if not product:
            return

        remove_ids = self.request.POST.getlist('remove_images')
        if remove_ids:
            ProductImage.objects.filter(product=product, id__in=remove_ids).delete()

        new_files = self.request.FILES.getlist('extra_images')
        if new_files:
            existing_count = product.gallery_images.count()
            for offset, image_file in enumerate(new_files):
                ProductImage.objects.create(
                    product=product,
                    image=image_file,
                    order=existing_count + offset
                )

class ProductCreateView(ProductFormMixin, AdminRequiredMixin, CreateView):
    model = Product
    template_name = 'products/product_form.html'
    success_url = reverse_lazy('product_list')

    def form_valid(self, form):
        messages.success(self.request, "Product created successfully!")
        return super().form_valid(form)

class ProductUpdateView(ProductFormMixin, AdminRequiredMixin, UpdateView):
    model = Product
    template_name = 'products/product_form.html'
    success_url = reverse_lazy('product_list')

    def form_valid(self, form):
        messages.success(self.request, "Product updated successfully!")
        return super().form_valid(form)

class ProductDeleteView(AdminRequiredMixin, DeleteView):
    model = Product
    template_name = 'products/product_confirm_delete.html'
    success_url = reverse_lazy('product_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "Product deleted successfully!")
        return super().delete(request, *args, **kwargs)

class RegisterView(CreateView):
    form_class = UserCreationForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        messages.success(self.request, "Account created successfully! Please login.")
        return super().form_valid(form)

class CustomLoginView(LoginView):
    template_name = 'registration/login.html'
    
    def form_valid(self, form):
        messages.success(self.request, f"Welcome back, {self.request.user.username}!")
        return super().form_valid(form)


class CustomLogoutView(LogoutView):
    next_page = reverse_lazy('login')

    def dispatch(self, request, *args, **kwargs):
        messages.success(request, "You have been logged out. See you soon!")
        return super().dispatch(request, *args, **kwargs)

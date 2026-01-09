from django.db import models
from django.urls import reverse

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('Electronics', 'Electronics'),
        ('Fashion', 'Fashion'),
        ('Home', 'Home & Kitchen'),
        ('Beauty', 'Beauty & Health'),
        ('Sports', 'Sports & Outdoors'),
        ('Books', 'Books'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    stock = models.IntegerField(default=0)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Other')
    is_featured = models.BooleanField(default=False)
    stock_threshold = models.IntegerField(default=5)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Product'
        verbose_name_plural = 'Products'

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('product_detail', args=[self.pk])

    @property
    def primary_image(self):
        """
        Returns the preferred image url for list/detail previews.
        Prioritizes the cover image, then the first gallery image.
        """
        if self.image:
            return self.image.url

        # If gallery data was prefetched this will not trigger a new query
        gallery = list(self.gallery_images.all()[:1])
        if gallery:
            return gallery[0].image.url
        return None

    @property
    def stock_status(self):
        """
        Helper for templates to render a consistent stock badge.
        """
        if self.stock > self.stock_threshold:
            return {'label': 'In Stock', 'color': '#4ade80', 'count': self.stock}
        if self.stock > 0:
            return {'label': 'Low Stock', 'color': '#fbbf24', 'count': self.stock}
        return {'label': 'Out of Stock', 'color': '#ef4444', 'count': 0}


class ProductImage(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='gallery_images'
    )
    image = models.ImageField(upload_to='products/gallery/')
    alt_text = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.product.name} - {self.image.name}"
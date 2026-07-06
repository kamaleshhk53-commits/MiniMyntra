from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Cart

# Home Page
def home(request):
    return render(request, "index.html")

# Product Listing
def product_list(request):
    products = Product.objects.all()
    return render(request, "products.html", {"products": products})

# Add to Cart
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    cart_item, created = Cart.objects.get_or_create(product=product)

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect("cart")

# Cart Page
def cart(request):
    items = Cart.objects.all()
    total = sum(item.product.price * item.quantity for item in items)

    return render(request, "cart.html", {
        "items": items,
        "total": total
    })
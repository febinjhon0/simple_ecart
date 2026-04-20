# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Cart, CartItem, Order

def product_list(request):
    products = Product.objects.all()
    return render(request, 'products.html', {'products': products})


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    cart_id = request.session.get('cart_id')
    if not cart_id:
        cart = Cart.objects.create()
        request.session['cart_id'] = cart.id
    else:
        cart = Cart.objects.get(id=cart_id)

    item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        item.quantity += 1
        item.save()

    return redirect('cart')


def view_cart(request):
    cart_id = request.session.get('cart_id')
    if not cart_id:
        return render(request, 'cart.html', {'items': []})

    cart = Cart.objects.get(id=cart_id)
    items = CartItem.objects.filter(cart=cart)

    total = sum(item.total_price() for item in items)

    return render(request, 'cart.html', {'items': items, 'total': total})


def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.delete()
    return redirect('cart')


def checkout(request):
    cart_id = request.session.get('cart_id')
    if not cart_id:
        return redirect('products')

    cart = Cart.objects.get(id=cart_id)

    if request.method == 'POST':
        name = request.POST['name']
        address = request.POST['address']

        Order.objects.create(cart=cart, name=name, address=address)

        del request.session['cart_id']
        return redirect('products')

    return render(request, 'checkout.html')
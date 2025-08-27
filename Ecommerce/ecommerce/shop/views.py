from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Order, OrderItem
from .forms import CheckoutForm

# Home Page
def home(request):
    products = Product.objects.all()
    cart = request.session.get("cart", {})
    cart_count = sum(cart.values())
    return render(request, "shop/home.html", {"products": products, "cart_count": cart_count})


# Product Detail Page
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart = request.session.get("cart", {})
    cart_count = sum(cart.values())
    return render(request, "shop/product_detail.html", {"product": product, "cart_count": cart_count})


# Add to Cart
def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})

    if str(product_id) in cart:
        cart[str(product_id)] += 1
    else:
        cart[str(product_id)] = 1

    request.session['cart'] = cart
    return redirect('cart')   # ✅ use correct URL name



# Remove from Cart
def remove_from_cart(request, pk):
    cart = request.session.get("cart", {})
    if str(pk) in cart:
        del cart[str(pk)]
    request.session["cart"] = cart
    return redirect("view_cart")


# View Cart
def cart_view(request):
    cart = request.session.get('cart', {})
    products = []
    total = 0

    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, id=product_id)
        products.append({
            'product': product,
            'quantity': quantity,
            'subtotal': product.price * quantity
        })
        total += product.price * quantity

    return render(request, "shop/cart.html", {
        'products': products,
        'total': total
    })



# Checkout
def checkout(request):
    cart = request.session.get("cart", {})
    if not cart:
        return redirect("home")

    products = []
    total = 0
    for pk, qty in cart.items():
        product = Product.objects.get(pk=pk)
        subtotal = product.price * qty
        total += subtotal
        products.append({"product": product, "qty": qty, "subtotal": subtotal})

    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.total = total
            order.save()

            for item in products:
                OrderItem.objects.create(
                    order=order,
                    product=item["product"].name,
                    qty=item["qty"],
                    price=item["product"].price,
                    subtotal=item["subtotal"],
                )

            request.session["cart"] = {}  # clear cart after order
            return redirect("order_success", order_id=order.id)
    else:
        form = CheckoutForm()

    return render(request, "shop/checkout.html", {"form": form, "products": products, "total": total})


# Order Success Page
def order_success(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    return render(request, "shop/order_success.html", {"order": order})






# from django.shortcuts import render, get_object_or_404, redirect
# from .models import Product, Order, OrderItem
# from .forms import CheckoutForm

# def home(request):
#     products = Product.objects.all()
#     cart = request.session.get("cart", {})
#     cart_count = sum(cart.values())
#     return render(request, "shop/home.html", {"products": products, "cart_count": cart_count})

# def product_detail(request, pk):
#     product = get_object_or_404(Product, pk=pk)
#     cart = request.session.get("cart", {})
#     cart_count = sum(cart.values())
#     return render(request, "shop/product_detail.html", {"product": product, "cart_count": cart_count})


# def add_to_cart(request, product_id):
#     cart = request.session.get('cart', {})

#     # store quantity
#     if str(product_id) in cart:
#         cart[str(product_id)] += 1
#     else:
#         cart[str(product_id)] = 1

#     request.session['cart'] = cart
#     return redirect('view_cart')


# def cart_view(request):
#     cart = request.session.get('cart', {})
#     products = []
#     total = 0

#     for product_id, quantity in cart.items():
#         product = get_object_or_404(Product, id=product_id)
#         products.append({
#             'product': product,
#             'quantity': quantity,
#             'subtotal': product.price * quantity
#         })
#         total += product.price * quantity

#     return render(request, 'cart/cart.html', {
#         'products': products,
#         'total': total
#     })





# # def add_to_cart(request, pk):
# #     cart = request.session.get("cart", {})
# #     cart[str(pk)] = cart.get(str(pk), 0) + 1
# #     request.session["cart"] = cart
# #     return redirect("cart")

# # def cart_view(request):
# #     cart = request.session.get("cart", {})
# #     products = []
# #     total = 0
# #     for pk, qty in cart.items():
# #         product = Product.objects.get(pk=pk)
# #         subtotal = product.price * qty
# #         total += subtotal
# #         products.append({"product": product, "qty": qty, "subtotal": subtotal})
# #     return render(request, "shop/cart.html", {"products": products, "total": total})

# def checkout(request):
#     cart = request.session.get("cart", {})
#     if not cart:
#         return redirect("home")

#     products = []
#     total = 0
#     for pk, qty in cart.items():
#         product = Product.objects.get(pk=pk)
#         subtotal = product.price * qty
#         total += subtotal
#         products.append({"product": product, "qty": qty, "subtotal": subtotal})

#     if request.method == "POST":
#         form = CheckoutForm(request.POST)
#         if form.is_valid():
#             order = form.save(commit=False)
#             order.total = total
#             order.save()
#             for item in products:
#                 OrderItem.objects.create(
#                     order=order,
#                     product=item["product"].name,
#                     qty=item["qty"],
#                     price=item["product"].price,
#                     subtotal=item["subtotal"]
#                 )
#             request.session["cart"] = {}  # clear cart
#             return redirect("order_success", order_id=order.id)
#     else:
#         form = CheckoutForm()

#     return render(request, "shop/checkout.html", {"form": form, "products": products, "total": total})

# def order_success(request, order_id):
#     order = get_object_or_404(Order, pk=order_id)
#     return render(request, "shop/order_success.html", {"order": order})

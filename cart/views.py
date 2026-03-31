from django.shortcuts import render, get_object_or_404
from.cart import Cart
from storeapp.models import Product
from django.http import JsonResponse
from django.contrib import messages

def cart_summary(request):
    # get thr cart
    cart=Cart(request)
    cart_products=cart.get_prods()
    quantities=cart.get_quants()
    totals=cart.cart_total()
    return render(request, 'cart_summary.html',{'cart_products':cart_products, 'quantities':quantities, 'totals':totals})


def cart_add(request):
#     get the cart
    cart=Cart(request)
#     test for post
    if request.POST.get('action') == 'post':
#         get stuff
         product_id= int(request.POST.get('product_id'))
         product_qty = int(request.POST.get('product_qty'))
#          lookup product in database
         product= get_object_or_404(Product, id=product_id)
#            save to session
         cart.add(product=product, quantity=product_qty)

         # get Cart quantity
         cart_quantity=cart.__len__()
#        return response
#        response= JsonResponse({'Product Name' : product.name})
         response = JsonResponse({'qty': cart_quantity})
         messages.success(request, ("Product Added To Cart "))
         return response
#
# 1. Create a cart object
# cart = Cart(request)
#
#
# This creates an instance of your custom Cart class.
#
# Passing request usually means the cart is stored in the session (request.session).
#
# From now on, cart lets you add, remove, or inspect items in the user’s cart.
#
# 2. Check that this is a POST action
# if request.POST.get('action') == 'post':
#
#
# This checks whether the incoming POST request has a field called "action" with the value "post".
#
# This is common in AJAX requests so the backend knows what kind of action is being performed.
#
# Example POST data:
#
# {
#   "action": "post",
#   "product_id": 3
# }
#
# 3. Get the product ID from the request
# product_id = int(request.POST.get('product_id'))
#
#
# Pulls product_id from the POST data.
#
# Converts it to an integer so it can be used in a database query.
#
# 4. Look up the product in the database
# product = get_object_or_404(Product, id=product_id)
#
#
# Tries to fetch the Product with that ID.
#
# If the product does not exist, Django automatically returns a 404 error.
#
# This is safer and cleaner than writing a try/except block.
#
# 5. Add the product to the cart ⚠️
# cart.add(product=Product)
#
#
# 🚨 Bug here
# You’re passing the Product class, not the actual product instance.
#
# ✅ Correct version:
#
# cart.add(product=product)
#
#
# product (lowercase) is the object you fetched from the database.
#
# Product (capital P) is the model class itself, which won’t work.
#
# 6. Create a JSON response
# response = JsonResponse({'Product Name:' : product.name})
#
#
# Sends a JSON response back to the browser.
#
# Useful for AJAX so the page doesn’t need to reload.
#
# The response will look like:
#
# {
#   "Product Name:": "T-Shirt"
# }
#
#
# (You might want to remove the colon from the key name, stylistically.)
#
# 7. Return the response
# return response
#
#
# Ends the view and sends the JSON back to the client.
#
# Cleaned-up version (recommended)
# cart = Cart(request)
#
# if request.POST.get('action') == 'post':
#     product_id = int(request.POST.get('product_id'))
#     product = get_object_or_404(Product, id=product_id)
#     cart.add(product=product)
#     return JsonResponse({'product_name': product.name})


def cart_delete(request):
    # get the cart
    cart = Cart(request)
    #     test for post
    if request.POST.get('action') == 'post':
        #         get stuff
        product_id = int(request.POST.get('product_id'))
        cart.delete(product=product_id)
        response = JsonResponse({'product': product_id})
        messages.success(request, ("item Deleted From Shopping Cart"))
        return response

def cart_update(request):
    # get the cart
    cart = Cart(request)
    #     test for post
    if request.POST.get('action') == 'post':
        #         get stuff
        product_id = int(request.POST.get('product_id'))
        product_qty = int(request.POST.get('product_qty'))
        cart.update(product=product_id, quantity=product_qty)
        response = JsonResponse({'qty':product_qty})
        messages.success(request, ("Your Cart Has Been Updated"))
        return response

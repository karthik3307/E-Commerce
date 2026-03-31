from storeapp.models import Product
class Cart:
    def __init__(self,request):
        self.session=request.session
        # get the current session key if it exists
        cart=self.session.get('session_key')
        #if the user is new, no  session key! create one!
        if 'session_key' not in request.session:
            cart=self.session['session_key']={}

        # make sure cart is available on all pages of site
        self.cart=cart

    def add(self, product, quantity):
        product_id = str(product.id)
        product_qty= str(quantity)
#       logic
        if product_id in self.cart:
            pass
        else:
            # self.cart[product_id] = {'price': str(product.price)}
            self.cart[product_id] = int(product_qty)
        self.session.modified=True


    def cart_total(self):
        #get product ids
        product_ids=self.cart.keys()
        # lookup those keys in our products database model
        products=Product.objects.filter(id__in=product_ids)
        # get the quantites
        quantities=self.cart
        # start counting at 0
        total=0
        for key,value in quantities.items():
            # convert key string into the int so we can do math
            key=int(key)
            for product in products:
                if product.id == key:
                    if product.is_sale:
                        #   it is an sale_price
                        total = total + (product.sale_price * value)
                    else:
                        # it is an regular price
                        total = total + (product.price * value)

        return total



    def __len__(self):
            return len(self.cart)


    def get_prods(self):
        # get ids from cart
        product_ids=self.cart.keys()
#         use ids to lookup products in database model
        products=Product.objects.filter(id__in=product_ids)
        #  return those looked up products
        return products

    def get_quants(self):
        quantities=self.cart
        return quantities

    def update(self, product, quantity):
        product_id=str(product)
        product_qty=int(quantity)
        # {'4':3, '2':5}
        # get the cart
        ourcart=self.cart

         # update the Dictionary/cart
        ourcart[product_id]= product_qty
        self.session.modified=True
        thing=self.cart
        return thing


    def delete(self, product):
        product_id=str(product)
        if product_id  in self.cart:
            del self.cart[product_id]

        self.session.modified=True


# self.cart means This Cart class uses Django sessions to store cart data.
#jQuery makes JavaScript easier by wrapping complex operations into simple, chainable methods. For instance,
#selecting and modifying elements that would take multiple lines of vanilla JavaScript can often be done in one line.
#jQuery is a fast, lightweight JavaScript library designed to simplify common web development tasks. Its motto, "write less,do more,
# highlights how it streamlines HTML DOM manipulation, event handling, animations, and Ajax interactions across browsers.



# // AJAX lets us send data to Django without refreshing the page-->
# <!--    // e.g. add items to the cart in the background-->
from django.shortcuts import render
from django.http import HttpResponse
from .models import *
from django.http import JsonResponse
import json
import datetime
from . utils import cookieCart,cartData,guestOrder

# Create your views here.
def store(request):
	data = cartData(request)
	cartItems = data['cartItems']
	
	products = Product.objects.all()
	context = {'products':products,'cartItems':cartItems}
	return render(request, 'ecomapp2/store.html', context)

def cart(request):
	data = cartData(request)
	cartItems = data['cartItems']
	order = data['order']
	items = data['items']	

	context = {'items':items,
			    'order':order,
				'cartItems':cartItems}
	print(items)
	return render(request, 'ecomapp2/cart.html', context)

def checkout(request):
	data = cartData(request)
	cartItems = data['cartItems']
	order = data['order']
	items = data['items']	
		
	context = {'items':items,
			    'order':order,
				'cartItems':cartItems}
	return render(request,'ecomapp2/checkout.html',context)

def UpdateItem(request):
	data = json.loads(request.body)
	productId = data['productID']
	action = data['action']

	print('action:',action)
	print('productID:',productId)

	customer = request.user.customer
	product = Product.objects.get(id=productId)
	order,created = Order.objects.get_or_create(customer=customer, complete=False)

	orderItem,created = OrderItem.objects.get_or_create(order=order, product=product)

	if action=='add':
		orderItem.quantity = (orderItem.quantity + 1)
	elif action=='remove':
		orderItem.quantity = (orderItem.quantity - 1)

	orderItem.save()

	if orderItem.quantity <= 0:
		orderItem.delete()
	return JsonResponse('Item was added ', safe=False)
def processOrder(request):
   

    transaction_id = datetime.datetime.now().timestamp()
    data = json.loads(request.body)

    # Determine customer and order
    if request.user.is_authenticated:
        customer = request.user.customer
        order, created = Order.objects.get_or_create(customer=customer, complete=False)
    else:
        customer, order = guestOrder(request, data)   # Use guestOrder logic

    # Set transaction ID
    order.transaction_id = transaction_id

    # Compare total and mark order complete
    total = float(data['form']['total'])
    if total == order.get_cart_total:
        order.complete = True
    order.save()

    # Create shipping address if needed
    if order.shipping:
        ShippingAddress.objects.create(
            customer=customer,
            order=order,
            address=data['shipping']['address'],
            city=data['shipping']['city'],
            state=data['shipping']['state'],
            zipcode=data['shipping']['zipcode'],
        )

    # Clear the cart
    if request.user.is_authenticated:
        # Delete all items from the order for logged-in user
        order.orderitem_set.all().delete()
    else:
        # Clear the cart cookie for guest user
        response = JsonResponse({'status': 'Payment submitted'})
        response.set_cookie('cart', '{}', path='/')
        return response

    return JsonResponse({'status': 'Payment submitted'})

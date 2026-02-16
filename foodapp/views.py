from django.contrib.auth.models import User
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login,authenticate,logout
from django.contrib.auth.decorators import login_required
from foodapp.models import Foods,Cart,CartItem,Category
from decimal import Decimal

# Create your views here.
def interface(request):
    items=CartItem.objects.all()
    return render(request,'interface.html',{'items':items})

def signup(request):
    if request.method == 'POST':
        username=request.POST.get('username')
        password1=request.POST.get('password1')
        password2=request.POST.get('password2')
        if password1!=password2:
            return HttpResponse('password is incorrect')
        if User.objects.filter(username=username).exists():
            return HttpResponse('username is taken')
        user=User.objects.create_user(username=username,password=password1)
        login(request, user)
        return redirect('interface')
    return render(request,'signup.html')

def login_v(request):
     if request.method == 'POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('interface')
        else:
            return HttpResponse('Invalid credentials')
     return render(request,'login.html')

def logout_v(request):
    logout(request)
    return redirect('interface')


def buildmenu(request,categories):
    total=0
    cart = Cart.objects.filter(user=request.user).first()
    cart_items=[]
    if cart:
        cart_items=CartItem.objects.filter(cart=cart)
        for item in cart_items:
            item.total_price=item.food.price*item.quantity
            total+=item.food.price*item.quantity
    discount=request.session.get('discount',0)
    total = Decimal(total)
    if total>=750 and discount:
        d_total = total * (Decimal(discount)/Decimal(100))
        g_total = total-d_total
        d_msg=f"Discount applied! You saved ₹{d_total:.2f}"
    elif total>=750:
        d_total = 0
        g_total = total-d_total
        d_msg=f" APPLY A COUPON : "
    else:
        d_total=0
        g_total=total-d_total
        d_msg=f"Add items worth ₹750 or more to unlock discounts"
    return {
        'categories': categories,
        'cart_items': cart_items,
        'subtotal': total,
        'g_total': g_total,
        'd_total': d_total,
        'discount': discount,
        'd_msg':d_msg,
    }

@login_required(login_url='login')
def menu(request): 
    if request.method=='POST':
        cart = Cart.objects.filter(user=request.user).first()
        food = Foods.objects.get(id=request.POST.get('food_id'))
        if not cart:
            cart = Cart.objects.create(user=request.user)
        cart_item = CartItem.objects.filter(cart=cart, food=food).first()
        if cart_item:
            cart_item.quantity += 1
            cart_item.save()
        else:
            CartItem.objects.create(cart=cart, food=food, quantity=1)
        return redirect('menu')
    categories = Category.objects.all()
    context = buildmenu(request, categories)
    context['all_categories']=Category.objects.all()
    return render(request,'menu.html',context)

def discounts(request):
    if request.method=='POST':
        code=request.POST.get('coupon_code').strip().upper()
        if code=="CODE20":
            request.session['discount']= 20
        else:
            request.session['discount']= 0
    return redirect('menu')

def increase_quantity(request,id):
    if request.method=='POST':
        item=CartItem.objects.filter(id=id,cart__user=request.user).first()
        item.quantity+=1
        item.save()
    return redirect('menu')

def decrease_quantity(request,id):
    if request.method=='POST':
        item=CartItem.objects.filter(id=id,cart__user=request.user).first()
        if item.quantity>1:
            item.quantity-=1
            item.save()
        else:
            item.delete()
    return redirect('menu')

def delete(request,id):
    if request.method=='POST':
        item=CartItem.objects.filter(id=id,cart__user=request.user).first()
        item.delete()
    return redirect('menu')

def menu_section(request,id):
    categories=Category.objects.filter(id=id)
    context=buildmenu(request,categories)
    context['all_categories']=Category.objects.all()
    return render(request,'menu.html',context)
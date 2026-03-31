from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, logout, login
from storeapp.models import Product, Category
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django import forms
from.forms import SignUpForm, UpdateUserForm, ChangePasswordForm

def update_password(request):
    if request.user.is_authenticated:
        current_user=request.user
    #     did they fill out the form
        if request.method=='POST':
            form=ChangePasswordForm(current_user, request.POST)
            if form.is_valid():
                form.save()
                messages.success(request,("Your Password Has Been Updated..."))
                login(request,current_user)
                return redirect('update_user')
            else:
                for error in list(form.errors.values()):
                    messages.error(request,error)
                    return redirect('update_password')

        else:
           form=ChangePasswordForm(current_user)
           return render(request, 'update_password.html', {'form':form})
    else:
        messages.success(request, ("You Must Be Logged In To View Page"))
        return redirect('home')



def update_user(request):
    if request.user.is_authenticated:
        current_user = User.objects.get(id=request.user.id)
        user_form=UpdateUserForm(request.POST or None, instance=current_user)
        if user_form.is_valid():
            user_form.save()
            login(request, current_user)
            messages.success(request, (" User has Been Updated!!"))
            return redirect('home')
        return render(request, 'update_user.html', {'user_form':user_form})

    else:
        messages.success(request, ("You Must Be Logged In To Access That Page"))
        return redirect('home')

def category_summary(request):
    categories=Category.objects.all()
    return render(request, 'category_summary.html', {'categories':categories})

def category(request,foo):
    # replace hyphens with spaces
    foo = " ".join(foo.replace('-', ' ').split())
    # Convert URL slug to readable category name
    # slug=slug.replace('-','')
    #look up  the category
    try:
        category=Category.objects.get(name=foo)
        products= Product.objects.filter(category=category)
        return render(request,'category.html', {'products':products ,'category':category})

    except:
        messages.success(request, ("that category doesn't Exit...."))
        return redirect('home')


def product(request,pk):
    product = Product.objects.get(id=pk)
    return render(request, 'product.html', {'product': product})


def home(request):
    products=Product.objects.all()
    return render(request,'home.html',{'products':products})

def about(request):
    return render(request,'about.html',{})

def login_user(request):
    if request.method=="POST":
        username= request.POST['username']
        password=request.POST['password']
        user=authenticate(request, username=username, password=password)
        if user is not None:
            #   if credientials are correct then user is not none(means user is exist) . if credientials is wrong the user is none(means user not exist)
            # username = srikanth
            # password = 1234
            # Then Django returns a User object:
            #  user = < User: srikanth >
            # Now check:
            # if user is not None:
            #     print("Login successful")
            # else:
            #     print("Login failed")
            # What Python sees:
            # < User: srikanth > is not None   → True
            # Output:
            # Login successful
            # ✔ Because something exists
            #
            # ❌ Case
            # 2: Wrong credentials Suppose
            # password is wrong:
            #
            # user = authenticate(username="srikanth", password="wrongpass")
            # Django returns:(
            # user) = None
            # Now the same
            # check:
            # if user is not None:
            #     print("Login successful")
            # else:
            #     print("Login failed")
            # What Python sees:
            # None is not None   → False
            # Output: Login failed
            # ✔ Because nothing exists

            login(request, user)
            messages.success(request,("You have been Loggeed In"))
            return redirect('home')
        else:
            messages.success(request, ("There was an error, please try again"))
            return redirect('login')
    else:
      return render(request,'login.html',{})

def logout_user(request):
     logout(request)
     messages.success(request, ("you have been logged out....Thank for stopping for..."))
     return redirect('home')

def register_user(request):
      form = SignUpForm()
      if request.method=="POST":
          form=SignUpForm(request.POST)
          if form.is_valid():
            form.save()
            username=form.cleaned_data['username']
            password=form.cleaned_data['password1']
            user=authenticate(username=username, password=password)
            login(request, user)
            messages.success(request, ("you have registered successfully"))
            return redirect('home')
          else:
              messages.success(request, ("whoops! there was a problem "))
              return redirect('register')
      else:
          return render(request,'register.html', {'form':form})

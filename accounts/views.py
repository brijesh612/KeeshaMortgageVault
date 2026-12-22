from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required

import accounts

# Create your views here.

# customer registration
def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('customer_dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'accounts/register.html',{'form':form})

# customer login
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('customer_dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html',{'form':form})

# logout
def logout_view(request):
    logout(request)
    return redirect('login')

# private page only for customer 
@login_required(login_url='login')
def customer_dashboard(request):
    return render(request, 'accounts/customer_dashboard.html')

# admin/staff page only
@login_required(login_url='login')
def staff_dashboard(request):
    return render(request, 'accounts/staff_dashboard.html')
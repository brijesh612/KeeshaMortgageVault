from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout, authenticate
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
    # Check if the logged-in user is admin/staff before logging out
    is_admin = request.user.is_staff or request.user.is_superuser
    logout(request)
    
    if is_admin:
        return redirect('admin_login')  # Redirect admin to admin login
    return redirect('login')            # Redirect normal user to user login


# private page only for customer 
@login_required(login_url='login')
def customer_dashboard(request):
    return render(request, 'accounts/customer_dashboard.html')

# admin / staff login
def admin_login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            if user.is_superuser:
                login(request, user)
                return redirect('admin_dashboard')  # Superuser -> Admin Dashboard
            elif user.is_staff:
                login(request, user)
                return redirect('staff_dashboard')  # Staff -> Staff Dashboard

        return render(request, 'accounts/admin_login.html', {'error': 'Invalid Admin/Staff credentials'})
    return render(request, 'accounts/admin_login.html')

# admin dashboard view
@login_required(login_url='admin_login')
def admin_dashboard(request):
    if not request.user.is_superuser:
        return redirect('staff_dashboard' if request.user.is_staff else 'customer_dashboard')
    return render(request, 'accounts/admin_dashboard.html')

# staff dashboard page only
@login_required(login_url='login')
def staff_dashboard(request):
    if not(request.user.is_staff or request.user.is_superuser):
        return redirect('customer_dashboard')
    return render(request, 'accounts/staff_dashboard.html')

from django.shortcuts import render
from django.http import JsonResponse

# Create your views here.

# Step 1 API: Health check endpoint
def health_check(request):
    return JsonResponse({'status': 'ok'})

# Step 2 View: Landing Page & Mortgage Showcase
def home(request):
    services = [
        {'title': 'First-Time Buyer (FTB)', 'desc': 'Step-by-step guidance, low deposit options, and Agreement in Principle support.'},
        {'title': 'Remortgage', 'desc': 'Switch to a better rate or release equity from your existing UK property.'},
        {'title': 'Buy-to-Let (BTL)', 'desc': 'Specialist landlord mortgages for single lets and limited company SPVs.'},
        {'title': 'Protection', 'desc': 'Life insurance, critical illness cover, and income protection for your family.'},
    ]
    return render(request, 'home.html',{'services':services})

def about(request):
    return render(request, 'about.html')
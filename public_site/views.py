from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, 'public_site/home.html')

def about(request):
    return render(request, 'public_site/about.html')

def contact(request):
    return render(request, 'public_site/contact.html')

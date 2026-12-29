from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, 'public_site/home.html')

def about(request):
    return render(request, 'public_site/about.html')

def contact(request):
    return render(request, 'public_site/contact.html')

def mortgage_options(request):
    return render(request, 'public_site/mortgage_options.html')

def calculator(request):
    return render(request, 'public_site/calculator.html')

def book_consultation(request):
    return render(request, 'public_site/book_consultation.html')

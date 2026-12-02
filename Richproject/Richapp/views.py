from django.shortcuts import render

def home(request):
    return render(request, 'Richapp/home.html')

def about(request):
    return render(request, 'Richapp/about.html')

def contact(request):
    return render(request, 'Richapp/contact.html')

def categories(request):
    return render(request, 'Richapp/categories.html')

def shop_parts(request):
    return render(request, 'Richapp/shop_parts.html')

def gallery(request):
    return render(request, 'Richapp/gallery.html')
# Create your views here.

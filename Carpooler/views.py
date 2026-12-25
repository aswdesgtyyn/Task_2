# mysite/views.py
from django.shortcuts import render

def home(request):
    return render(request, "index.html")

def contact(request):
    return render(request, "contact.html")

def about(request):
    return render(request, "about.html")

def e403(request, exception):
    return render(request, "403.html")

def e404(request, exception):
    return render(request, "404.html")
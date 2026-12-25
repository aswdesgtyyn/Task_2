# mysite/views.py
from django.shortcuts import render

def index(request):
    return render(request, "index.html")

def e403(request, exception):
    return render(request, "403.html")

def e404(request, exception):
    return render(request, "404.html")
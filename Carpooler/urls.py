from django.contrib import admin
from django.urls import path, include
from . import views

handler404 = "Carpooler.views.e404"
handler403 = "Carpooler.views.e404"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('user/', include("requester.urls")),
    path('coord/', include("coordinator.urls")),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact')
]


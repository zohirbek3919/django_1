
from django.contrib import admin
from django.urls import path
from django.http import HttpRequest, HttpResponse

from django.contrib import admin
from django.urls import path
from django.http import HttpRequest, HttpResponse

def home(request: HttpRequest) -> HttpResponse: 
    return HttpResponse('<h1 style="color: aqua;">Salom dunyo</h1>')

def about(request: HttpRequest) -> HttpResponse: 
    return HttpResponse('<h1 style="color: red;">Bizning manzil: Terakmozor 55 uy. tel: +998901234567</h1>')

def kitob(request: HttpRequest) -> HttpResponse: 
    return HttpResponse('<h1 style="color: blue;">Atom odatlari</h1>')

def sana(request: HttpRequest) -> HttpResponse: 
    return HttpResponse('<h1 style="color: yellow;">Bugun juma</h1>')

def hi(request: HttpRequest) -> HttpResponse: 
    return HttpResponse('<h1 style="color: green;">Hello</h1>')

def nt(request: HttpRequest) -> HttpResponse: 
    return HttpResponse('<h1 style="color: aqua;">najot talim</h1>')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path('about/', about),
    path('kitob/', kitob),
    path('sana/', sana),
    path('hi/', hi),
    path('nt/',nt)
]

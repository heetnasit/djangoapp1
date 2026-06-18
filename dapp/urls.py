from django.urls import path 
from . import views

urlpatterns = [
    path('',views.homepage,name='home'),
    path('home/',views.homepage,name='home'),
     path('about/',views.aboutpage,name='about'),
     path('contact/',views.contactpage,name='contact'),
     path('contactprocess/',views.contactprocess),
     path('shop/',views.shop,name='shop'),
     path ('saveSession',views.saveSessionData),
     path ('getSession',views.getSessionData),
     path ('getSession2',views.getSessionData2),
     path ('removeSession',views.deleteSessionData),
    path('login',views.loginpage),
    path('loginprocess',views.loginprocess),
    path('dashboard',views.dashboard),
    path('logout',views.logout)
]
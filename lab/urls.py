
"""
URL configuration for lab project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index),
    path('about.html',views.about),
    path('services.html',views.ser),
    path('login.html',views.logi),
    path('user.html',views.uregis),
    path('lab.html',views.lregis),
    path('pro',views.profile),
    path('prof',views.profile1),
    path('profi',views.profile2),
    path('ad',views.adm),
    path('delete',views.delete),
    path('update',views.update),
    path('lb',views.lbs),
    path('profile',views.prof),
    path('chpass',views.changepass),
    path('chpassword',views.chpass),
    path('vlab',views.vlab),
    path('deletelab',views.deletelab),
    path('labwarning',views.warning),
    path('labwar',views.labwarning),
    path('uplab',views.uplab),
    path('up',views.lupdate),
    path('userpro',views.userprof),
    path('userup',views.upuser),
    path('userupdate',views.userupdate),
    path('logout',views.logout),
    path('locfil.html',views.locfil),
    path('addserv',views.addservice),
    path('viewserv',views.viewservice),
    path('can',views.cancelser),
    path('upserv',views.upservice),
    path('updateserv',views.updateser),




    path('medlab/<a>',views.medlab),
    path('det',views.details),
    path('services',views.services),
    path('logoutt',views.logoutt),



    path('book',views.appointment),
    path('viewapp',views.viewappo),
    path('bookreq',views.bookrequest),


    path('payment',views.payment1),
    path('accept',views.approve),
    path('reject',views.reject),
    path('pay/<int:id>',views.pay),
    path('vbook',views.adbook),
    path('paycancel',views.cancel),
    path('contact.html',views.cont),
    path('comp',views.comp),
    path('adviewco',views.advicomp),
    path('adviewcon',views.advicont),
    path('usviewcomp',views.usviewcomp),
    path('labviewcon',views.labviewsconf),
    #payment
    path('success',views.success),
    path('payt',views.adpayt),
    path('adpaytotal',views.adpaytot),
    path('paylab',views.labpay),
    path('labpaytotal',views.labpaytot),
    #result
    path('labre/<a>',views.labresult),
    path('labpayview',views.labviewscon),
    path('viewresult',views.uderviewres),
    #forgot password
    path('forgot',views.forgot_password,name="forgot"),
    path('reset/<token>',views.reset_password,name='reset_password'),





]

if settings.DEBUG:
    urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)



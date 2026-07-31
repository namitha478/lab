from django.contrib import admin

# Register your models here.
from.models import *
admin.site.register(login)
admin.site.register(user)
admin.site.register(lab)
admin.site.register(service)
admin.site.register(booking)
admin.site.register(contact)
admin.site.register(complaint)
admin.site.register(payment)
admin.site.register(adpay)
admin.site.register(result)
admin.site.register(PasswordReset)

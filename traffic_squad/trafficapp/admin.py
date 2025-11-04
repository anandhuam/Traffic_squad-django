from django.contrib import admin

# Register your models here.
from .models import *

admin.site.register(Login)
admin.site.register(User)
admin.site.register(Police)
admin.site.register(Vehicle)
admin.site.register(News)
admin.site.register(Challan)
admin.site.register(TrafficRule)


from django.contrib import admin
from .models import Car, Modifications, Race

# Register your models here.
admin.site.register(Car)
admin.site.register(Modifications)
admin.site.register(Race)

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from shop.models import User

# Register your models here.

class CustomUserAdmin(BaseUserAdmin):
    fieldsets = UserAdmin.fieldsets + (('role',{"fields":["role"]}),)
    add_fieldsets = UserAdmin.add_fieldsets + (('role',{"fields":['role']}),)


admin.site.register(User, CustomUserAdmin)


from django.contrib import admin
from django.contrib.auth.models import User

from foodapp.models import Category, Foods,Cart

# Register your models here.
class CategoryAdmin(admin.ModelAdmin):
    list_display=('name',)

class FoodsAdmin(admin.ModelAdmin):
    list_display=('name','price','is_available','category')
    list_filter = ('is_available','category')
admin.site.register(Category,CategoryAdmin)
admin.site.register(Foods,FoodsAdmin)
admin.site.register(Cart)
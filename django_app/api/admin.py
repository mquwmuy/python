from django.contrib import admin
from .models import ApiUser


@admin.register(ApiUser)
class ApiUserAdmin(admin.ModelAdmin):
    list_display = ('id', 'email', 'role', 'created_at')
    search_fields = ('email',)
    list_filter = ('role',)

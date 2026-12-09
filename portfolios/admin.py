from django.contrib import admin
from .models import (
    Category,
    Comment,
    Holding,
    Like,
    Portfolio,
)

admin.site.register(Category)
admin.site.register(Comment)
admin.site.register(Holding)
admin.site.register(Like)

class Portfolio_Admin(admin.ModelAdmin):
    list_display = (
        'title',
        'category',
        'author',
        'created_at',
    )

admin.site.register (
    Portfolio,
    Portfolio_Admin,
)
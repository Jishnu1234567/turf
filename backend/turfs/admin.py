
from django.contrib import admin
from .models import SportCategory, Turf, TurfImage


@admin.register(SportCategory)
class SportCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('name',)


class TurfImageInline(admin.TabularInline):
    model = TurfImage
    extra = 1


@admin.register(Turf)
class TurfAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'owner',
        'city',
        'price_per_hour',
        'approval_status',
        'is_active'
    )

    list_filter = (
        'approval_status',
        'is_active',
        'city',
        'surface_type'
    )

    search_fields = ('name', 'city', 'owner__username')
    filter_horizontal = ('sports',)
    inlines = [TurfImageInline]


@admin.register(TurfImage)
class TurfImageAdmin(admin.ModelAdmin):
    list_display = ('turf', 'is_primary', 'uploaded_at')

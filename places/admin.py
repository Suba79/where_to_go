from django.contrib import admin
from django.utils.html import format_html

from .models import Image, Place


class ImageInline(admin.TabularInline):
    model = Image
    extra = 1
    readonly_fields = ['preview']
    fields = ['image', 'preview', 'position']

    @admin.display(description='Preview')
    def preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-height: 200px; '
                'max-width: 100%; width: auto; height: auto;">',
                obj.image.url,
            )
        return '—'


@admin.register(Place)
class PlaceAdmin(admin.ModelAdmin):
    inlines = [ImageInline]


admin.site.register(Image)
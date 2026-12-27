from adminsortable2.admin import SortableAdminBase, SortableStackedInline
from django.contrib import admin
from django.utils.html import format_html

from .models import Image, Place


class ImageInline(SortableStackedInline):
    model = Image
    extra = 0
    readonly_fields = ['preview']
    fields = ['image', 'preview', 'position']

    @admin.display(description='Preview')
    def preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-height: 200px; '
                'max-width: 300px; width: auto; height: auto;">',
                obj.image.url,
            )
        return '—'


@admin.register(Place)
class PlaceAdmin(SortableAdminBase, admin.ModelAdmin):
    inlines = [ImageInline]
    search_fields = ['title']


@admin.register(Image)
class ImageAdmin(admin.ModelAdmin):
    autocomplete_fields = ['place']
from django.contrib import admin
from .models import HeroImage,Notices,HeroNotices,HighAchiever, PopUpNotice
# Register your models here


@admin.register(PopUpNotice)
class PopUpNoticeAdmin(admin.ModelAdmin):
    list_display = ("title_en", "title_ne", "created_at")
    readonly_fields = ("created_at",)

    def has_add_permission(self, request):
        # Allow only one record
        if PopUpNotice.objects.exists():
            return False
        return super().has_add_permission(request)

@admin.register(HeroImage)
class HeroImageAdmin(admin.ModelAdmin):
    list_display = ['title_en', 'title_ne', 'image']

    # Disable Add button if one instance exists
    def has_add_permission(self, request):
        if HeroImage.objects.count() >= 5:
            return False
        return True
# admin.site.register(Notices)
# admin.site.register(HeroNotices)



@admin.register(HighAchiever)
class HighAchieverAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name_en",
        "title_en",
        "gpa",
    )

    search_fields = (
        "name_en",
        "name_ne",
        "title_en",
        "title_ne",
    )

    list_filter = (
        "gpa",
    )

    ordering = ("-gpa",)

    fieldsets = (
        ("English Information", {
            "fields": ("name_en", "title_en")
        }),
        ("Nepali Information", {
            "fields": ("name_ne", "title_ne")
        }),
        ("Academic Info", {
            "fields": ("gpa", "image")
        }),
    )

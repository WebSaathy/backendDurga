# from django.contrib import admin
# from .models import Notitce, LatestUpdate, NewsAndEvents, NewsAndEventsParagraph

# # Register simple models normally
# admin.site.register(Notitce)
# admin.site.register(LatestUpdate)

# # 🔑 Inline for paragraphs
# class NewsAndEventsParagraphInline(admin.StackedInline):
#     model = NewsAndEventsParagraph
#     extra = 1  # how many empty paragraph boxes appear by default

# # 🔑 Admin for NewsAndEvents with inline paragraphs
# @admin.register(NewsAndEvents)
# class NewsAndEventsAdmin(admin.ModelAdmin):
#     inlines = [NewsAndEventsParagraphInline]



from django.contrib import admin
from .models import (
    Notice,
    LatestUpdate,
    NewsAndEvents,
    NewsAndEventsParagraph,
    AcademicCalendar,
    BusRoute,
    GalleryYear, Gallery

    
)

# ---------- Notice ----------
@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ("title_en", "title_ne", "nepali_date_en","pdf_file", "created_at")
    search_fields = ("title_en", "title_ne")
    list_filter = ("created_at",)

    fieldsets = (
        ("English", {
            "fields": ("title_en", "content_en", "nepali_date_en")
        }),
        ("Nepali", {
            "fields": ("title_ne", "content_ne", "nepali_date_ne")
        }),
        ("File", {
            "fields": ("pdf_file",),
        }),

    )


# ---------- Latest Update ----------
@admin.register(LatestUpdate)
class LatestUpdateAdmin(admin.ModelAdmin):
    list_display = ("title_en", "title_ne", "nepali_date_en", "created_at")
    search_fields = ("title_en", "title_ne")

    fieldsets = (
        ("English", {
            "fields": ("title_en", "content_en", "nepali_date_en")
        }),
        ("Nepali", {
            "fields": ("title_ne", "content_ne", "nepali_date_ne")
        }),
    )


# ---------- News Paragraph Inline ----------
class NewsParagraphInline(admin.TabularInline):
    model = NewsAndEventsParagraph
    extra = 1


# ---------- News and Events ----------
@admin.register(NewsAndEvents)
class NewsAndEventsAdmin(admin.ModelAdmin):
    list_display = ("title_en", "title_ne", "nepali_date_en","image", "created_at")
    search_fields = ("title_en", "title_ne")

    inlines = [NewsParagraphInline]

    fieldsets = (
        ("English", {
            "fields": ("title_en", "subtitle_en" ,"image", "nepali_date_en")
        }),
        ("Nepali", {
            "fields": ("title_ne", "subtitle_ne", "nepali_date_ne")
        }),
    )


# ---------- Academic Calendar ----------
@admin.register(AcademicCalendar)
class AcademicCalendarAdmin(admin.ModelAdmin):
    list_display = ("title_en", "title_ne")
    search_fields = ("title_en", "title_ne")

    fieldsets = (
        ("English", {
            "fields": ("title_en",)
        }),
        ("Nepali", {
            "fields": ("title_ne",)
        }),
        ("File", {
            "fields": ("pdf_file",)
        }),
    )


# ---------- Bus Route ----------
@admin.register(BusRoute)
class BusRouteAdmin(admin.ModelAdmin):
    list_display = (
        "route_no_en",
        "route_area_en",
        "pickup_point_en",
        "bus_no_en"
    )

    search_fields = (
        "route_no_en",
        "route_area_en",
        "route_area_ne",
        "pickup_point_en",
        "pickup_point_ne",
    )

    fieldsets = (
        ("Route no",{
            "fields":("route_no_en","route_no_ne",)
        }),
        ("Route Area", {
            "fields": ("route_area_en", "route_area_ne")
        }),
        ("Pickup Point", {
            "fields": ("pickup_point_en", "pickup_point_ne")
        }),
        ("Pickup Time", {
            "fields": ("pickup_time_en", "pickup_time_ne")
        }),
        ("Return Time", {
            "fields": ("return_time_en", "return_time_ne")
        }),
        ("Bus Number", {
            "fields": ("bus_no_en", "bus_no_ne")
        }),
        ("File", {
            "fields": ("pdf_file",)
        }),
    )
    
    
@admin.register(GalleryYear)
class GalleryYearsAdmin(admin.ModelAdmin):
    list_display = ("year_en", "year_ne")
    search_fields = ("year_en", "year_ne")
    ordering = ("-year_en",)


@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ("title_en", "gallery_year", "is_event", "uploaded_at")
    list_filter = ("gallery_year", "is_event", "uploaded_at")
    search_fields = ("title_en", "title_ne")
    ordering = ("-uploaded_at",)

    fieldsets = (
        ("Basic Info", {
            "fields": ("gallery_year", "title_en", "title_ne")
        }),
        ("Media", {
            "fields": ("image", "link")
        }),
        ("Settings", {
            "fields": ("is_event",)
        }),
    )
from django.contrib import admin
from .models import (
    Introduction,
    # PrincipleMessage,
    # ChairPersonMessage,
    Principal,
    VicePrincipal,
    HistoryYear,
    HistoryEvent,
    Team, Faculty
)


class HistoryEventInline(admin.StackedInline):
    model = HistoryEvent
    extra = 1
    fields = ("title_en", "title_ne")


@admin.register(Introduction)
class IntroductionAdmin(admin.ModelAdmin):
    list_display = ("title_en", "title_ne")
    search_fields = ("title_en", "title_ne")


# @admin.register(PrincipleMessage)
# class PrincipleMessageAdmin(admin.ModelAdmin):
#     list_display = ("title_en", "title_ne")
#     search_fields = ("title_en", "title_ne")


# @admin.register(ChairPersonMessage)
# class ChairPersonMessageAdmin(admin.ModelAdmin):
#     list_display = ("title_en", "title_ne")
#     search_fields = ("title_en", "title_ne")


@admin.register(Principal)
class PrincipalAdmin(admin.ModelAdmin):
    list_display = ("name_en", "position_en", "faculty_en")
    search_fields = ("name_en", "name_ne", "position_en", "position_ne", "faculty_en", "faculty_ne")


@admin.register(VicePrincipal)
class VicePrincipalAdmin(admin.ModelAdmin):
    list_display = ("name_en", "position_en", "faculty_en")
    search_fields = ("name_en", "name_ne", "position_en", "position_ne", "faculty_en", "faculty_ne")


@admin.register(HistoryYear)
class HistoryYearAdmin(admin.ModelAdmin):
    list_display = ("Year_en", "Year_ne")
    search_fields = ("Year_en", "Year_ne")
    ordering = ("Year_en",)
    inlines = [HistoryEventInline]


@admin.register(HistoryEvent)
class HistoryEventAdmin(admin.ModelAdmin):
    list_display = ("title_en", "title_ne", "year")
    search_fields = ("title_en", "title_ne", "year__Year_en", "year__Year_ne")
    list_filter = ("year",)
    ordering = ("year__Year_en", "title_en")
    
@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ("name_en", "name_ne","order")
    search_fields = ("name_en", "name_ne")
    ordering = ("order",)


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ("name_en", "position_en", "faculty", "order")
    list_filter = ("faculty",)
    search_fields = ("name_en", "name_ne", "position_en", "position_ne")
    ordering = ("order", "name_en")
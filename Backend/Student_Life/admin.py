from django.contrib import admin
from .models import Activities, UniformedAndServiceBaseActivities, SportsAchievements, SchoolCaptain, ClubsAndHouseCaptain, Facility, CommunityProgram,FeatureFacility, FeatureFacilityDescription
# Register your models here.

admin.site.register(Activities)
admin.site.register(UniformedAndServiceBaseActivities)
admin.site.register(SportsAchievements)
admin.site.register(SchoolCaptain)
admin.site.register(ClubsAndHouseCaptain)
admin.site.register(Facility)
admin.site.register(CommunityProgram)


class FeatureFacilityDescriptionInline(admin.TabularInline):
    model = FeatureFacilityDescription
    extra = 1


@admin.register(FeatureFacility)
class FeatureFacilityAdmin(admin.ModelAdmin):
    list_display = ("id", "title_en", "title_ne")
    search_fields = ("title_en", "title_ne")
    inlines = [FeatureFacilityDescriptionInline]


@admin.register(FeatureFacilityDescription)
class FeatureFacilityDescriptionAdmin(admin.ModelAdmin):
    list_display = ("id", "feature_facility", "description_en", "description_ne")
    search_fields = ("description_en", "description_ne")
    list_filter = ("feature_facility",)
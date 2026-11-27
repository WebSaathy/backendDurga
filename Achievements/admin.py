from django.contrib import admin
from .models import Years, Class, Achievements,TrophiesCollection,StudentSays
# from admincharts.admin import AdminChartMixin
# Register your models here.
admin.site.register(Years)
admin.site.register(Class)
admin.site.register(Achievements)
admin.site.register(TrophiesCollection)
admin.site.register(StudentSays)


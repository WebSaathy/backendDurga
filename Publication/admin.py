from django.contrib import admin
from .models import SchoolPublication,TeacherPublication,StudentPublication
# Register your models here.


admin.site.register(SchoolPublication)
admin.site.register(TeacherPublication)
admin.site.register(StudentPublication)
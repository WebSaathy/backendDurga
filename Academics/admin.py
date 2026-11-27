from django.contrib import admin
from .models import AcademicPrograms, AcademicHead, AcademicPoint, Evaluation_And_Grading,LearningResources

# Inline for points under a head



@admin.register(LearningResources)
class LearningResourceAdmin(admin.ModelAdmin):

    list_display = (
        "sn_en",
        "sn_ne",
        "class_name_en",
        "class_name_ne",
        "title_en",
        "title_ne",
        "pdf_file"
    )

    search_fields = (
        "class_name_en",
        "class_name_ne",
        "title_en",
        "title_ne"
    )

    list_filter = (
        "class_name_en",
    )

    ordering = ("sn_en",)

    fieldsets = (
        ("Serial Number", {
            "fields": ("sn_en", "sn_ne")
        }),

        ("Class Information", {
            "fields": ("class_name_en", "class_name_ne")
        }),

        ("Title", {
            "fields": ("title_en", "title_ne")
        }),

        ("Description", {
            "fields": ("description_en", "description_ne")
        }),

        ("PDF File", {
            "fields": ("pdf_file",)
        }),
    )


@admin.register( Evaluation_And_Grading)
class EvaluationAndGradingAdmin(admin.ModelAdmin):

    list_display = (
        "sn_en",
        "sn_ne",
        "title_en",
        "title_ne",
        "pdf_file",
        "created_at"
    )

    search_fields = (
        "title_en",
        "title_ne"
    )

    ordering = ("sn_en",)

    fieldsets = (

        ("Serial Number", {
            "fields": ("sn_en", "sn_ne")
        }),

        ("Title", {
            "fields": ("title_en", "title_ne")
        }),

        ("Description", {
            "fields": ("description_en", "description_ne")
        }),

        ("PDF File", {
            "fields": ("pdf_file",)
        }),

        ("Dates", {
            "fields": ("published_at",),
        }),
    )
    
class AcademicPointInline(admin.TabularInline):
    model = AcademicPoint
    extra = 1
    fields = ('text_en', 'text_ne', 'order')
    ordering = ('order',)


# Inline for heads under an academic
class AcademicHeadInline(admin.StackedInline):
    model = AcademicHead
    extra = 1
    fields = ('header_en', 'header_ne', 'order')
    ordering = ('order',)
    inlines = [AcademicPointInline]  # Note: Django admin does not support nested inlines by default


# Admin for Academic
@admin.register(AcademicPrograms)
class AcademicAdmin(admin.ModelAdmin):
    list_display = ('title_en', 'title_ne', 'order')
    search_fields = ('title_en', 'title_ne', 'description_en', 'description_ne')
    inlines = [AcademicHeadInline]
    ordering = ('order',)


# Admin for AcademicHead (optional, if you want separate editing)
@admin.register(AcademicHead)
class AcademicHeadAdmin(admin.ModelAdmin):
    list_display = ('academic', 'header_en', 'header_ne', 'order')
    search_fields = ('header_en', 'header_ne')
    inlines = [AcademicPointInline]
    ordering = ('order',)


# Admin for AcademicPoint (optional)
# @admin.register(AcademicPoint)
# class AcademicPointAdmin(admin.ModelAdmin):
#     list_display = ('head', 'text_en', 'text_ne', 'order')
#     search_fields = ('text_en', 'text_ne')
#     ordering = ('order',)
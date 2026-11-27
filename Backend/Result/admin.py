# import io

# import openpyxl
# from django.contrib import admin, messages
# from django.http import HttpResponse
# from django.shortcuts import redirect, render
# from django.urls import path

# from .excel_import import SAMPLE_HEADERS, SAMPLE_ROWS, ExcelImportError, import_excel_file
# from .models import StudentResult, SubjectMark
# from .utils import summarize_subjects


# class SubjectMarkInline(admin.TabularInline):
#     model = SubjectMark
#     extra = 6
#     fields = ("subject_name", "theory_marks", "practical_marks", "obtained_marks", "full_marks", "pass_marks")


# @admin.register(StudentResult)
# class StudentResultAdmin(admin.ModelAdmin):
#     list_display = (
#         "symbol_no",
#         "student_name",
#         "student_class",
#         "faculty",
#         "section",
#         "academic_year",
#         "exam_name",
#         "created_at",
#     )
#     list_filter = ("academic_year", "exam_name", "student_class", "faculty")
#     search_fields = ("student_name", "symbol_no")
#     ordering = ("student_class", "faculty", "symbol_no")
#     inlines = [SubjectMarkInline]
#     change_list_template = "Result/admin_change_list.html"

#     def get_urls(self):
#         custom_urls = [
#             path("dashboard/", self.admin_site.admin_view(self.dashboard_view), name="result_dashboard"),
#             path("dashboard/import/", self.admin_site.admin_view(self.import_view), name="result_import_excel"),
#             path("dashboard/sample/", self.admin_site.admin_view(self.sample_view), name="result_sample_excel"),
#         ]
#         return custom_urls + super().get_urls()

#     # ---- Dashboard ----------------------------------------------------

#     def dashboard_view(self, request):
#         results = (
#             StudentResult.objects.all()
#             .prefetch_related("subjects")
#             .order_by("student_class", "faculty", "symbol_no")
#         )

#         rows = []
#         for result in results:
#             summary = summarize_subjects(list(result.subjects.all()))
#             rows.append({
#                 "result": result,
#                 "total_obtained": summary["total_obtained"],
#                 "total_full": summary["total_full"],
#                 "gpa": summary["gpa"] if summary["gpa"] is not None else "-",
#                 "status": summary["result_status"],
#             })

#         context = dict(
#             self.admin_site.each_context(request),
#             title="Result Dashboard",
#             opts=self.model._meta,
#             rows=rows,
#             total_students=len(rows),
#             exam_choices=StudentResult.EXAM_CHOICES,
#         )
#         return render(request, "Result/admin_dashboard.html", context)

#     # ---- Excel import ---------------------------------------------------

#     def import_view(self, request):
#         if request.method != "POST":
#             return redirect("admin:result_dashboard")

#         academic_year = (request.POST.get("academic_year") or "").strip()
#         exam_name = (request.POST.get("exam_name") or "").strip()
#         uploaded_file = request.FILES.get("excel_file")

#         if not academic_year or not exam_name:
#             messages.error(request, "Academic Year and Examination are required.")
#             return redirect("admin:result_dashboard")

#         if not uploaded_file:
#             messages.error(request, "Please choose an Excel (.xlsx) or CSV file to upload.")
#             return redirect("admin:result_dashboard")

#         try:
#             summary = import_excel_file(uploaded_file, academic_year, exam_name)
#         except ExcelImportError as exc:
#             messages.error(
#                 request,
#                 f"Import failed - please fix the file and try again ({len(exc.errors)} issue(s) found):",
#             )
#             for err in exc.errors[:25]:
#                 messages.error(request, err)
#             if len(exc.errors) > 25:
#                 messages.error(request, f"...and {len(exc.errors) - 25} more.")
#         except Exception as exc:  # unexpected parse failure
#             messages.error(request, f"Import failed: {exc}")
#         else:
#             messages.success(
#                 request,
#                 f"Upload successful: {summary['created']} student(s) added, "
#                 f"{summary['updated']} updated ({summary['total']} total rows processed).",
#             )

#         return redirect("admin:result_dashboard")

#     # ---- Sample template --------------------------------------------

#     def sample_view(self, request):
#         wb = openpyxl.Workbook()
#         ws = wb.active
#         ws.title = "Results"
#         ws.append(SAMPLE_HEADERS)
#         for row in SAMPLE_ROWS:
#             ws.append(row)

#         buffer = io.BytesIO()
#         wb.save(buffer)
#         buffer.seek(0)

#         response = HttpResponse(
#             buffer.read(),
#             content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
#         )
#         response["Content-Disposition"] = 'attachment; filename="Durgalaxmi_Sample_Result.xlsx"'
#         return response
import io

import openpyxl

from django.contrib import admin, messages
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.urls import path

from .excel_import import (
    ExcelImportError,
    import_excel_file,
)

from .models import (
    ResultSettings,
    StudentResult,
    SubjectMark,
)


# =========================================================
# Subject Inline
# =========================================================

class SubjectMarkInline(admin.TabularInline):

    model = SubjectMark

    extra = 0

    fields = (
        "subject_name",

        "obtained_marks",
        "subject_type",
        "credit_hours",
        "grade",
        "gpa",

    )

    readonly_fields = ()


# =========================================================
# Result Visibility Setting
# =========================================================

@admin.register(ResultSettings)
class ResultSettingsAdmin(admin.ModelAdmin):

    list_display = ("__str__", "is_result_visible", "updated_at")
    list_editable = ("is_result_visible",)

    def has_add_permission(self, request):
        # Singleton: only one row, created automatically on first access.
        return not ResultSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


# =========================================================
# Student Result Admin
# =========================================================

@admin.register(StudentResult)
class StudentResultAdmin(admin.ModelAdmin):

    list_display = (
        "symbol_no",
        "student_name",
        "student_class",
        "faculty",
        "section",
        "academic_year",
        "exam_name",
        "gpa",
        "ng_count",
        "created_at",
    )

    list_filter = (
        "academic_year",
        "exam_name",
        "student_class",
        "faculty",
    )

    search_fields = (
        "student_name",
        "symbol_no",
    )

    ordering = (
        "student_class",
        "faculty",
        "symbol_no",
    )

    inlines = [
        SubjectMarkInline
    ]

    change_list_template = (
        "Result/admin_change_list.html"
    )

    # =====================================================
    # URLs
    # =====================================================

    def get_urls(self):

        custom_urls = [
            path(
                "dashboard/",
                self.admin_site.admin_view(
                    self.dashboard_view
                ),
                name="result_dashboard",
            ),

            path(
                "dashboard/import/",
                self.admin_site.admin_view(
                    self.import_view
                ),
                name="result_import_excel",
            ),

            path(
                "dashboard/sample/",
                self.admin_site.admin_view(
                    self.sample_view
                ),
                name="result_sample_excel",
            ),

            path(
                "dashboard/toggle-visibility/",
                self.admin_site.admin_view(
                    self.toggle_visibility_view
                ),
                name="result_toggle_visibility",
            ),
        ]

        return (
            custom_urls +
            super().get_urls()
        )

    # =====================================================
    # Dashboard
    # =====================================================

    def dashboard_view(self, request):

        results = (
            StudentResult.objects
            .all()
            .prefetch_related("subjects")
            .order_by(
                "student_class",
                "faculty",
                "symbol_no",
            )
        )

        rows = []

        for result in results:

            # -------------------------------------------------
            # IMPORTANT:
            #
            # Do NOT call summarize_subjects().
            #
            # GPA is already stored in StudentResult.gpa.
            # -------------------------------------------------

            total_obtained = 0
            total_full = 0

            for subject in result.subjects.all():

                try:
                    obtained = float(
                        subject.obtained_marks
                    )
                except (
                    TypeError,
                    ValueError,
                ):
                    obtained = None

                if obtained is not None:
                    total_obtained += obtained

                try:
                    full = float(
                        # subject.full_marks
                    )
                except (
                    TypeError,
                    ValueError,
                ):
                    full = None

                if full is not None:
                    total_full += full

            rows.append({
                "result": result,

                "total_obtained": (
                    total_obtained
                    if total_obtained
                    else "-"
                ),

                "total_full": (
                    total_full
                    if total_full
                    else "-"
                ),

                # DIRECTLY FROM EXCEL
                "gpa": (
                    result.gpa
                    if result.gpa
                    else "-"
                ),

                "status": "-",
            })

        context = dict(
            self.admin_site.each_context(request),

            title="Result Dashboard",

            opts=self.model._meta,

            rows=rows,

            total_students=len(rows),

            exam_choices=(
                StudentResult.EXAM_CHOICES
            ),

            result_settings=ResultSettings.get_solo(),
        )

        return render(
            request,
            "Result/admin_dashboard.html",
            context,
        )

    # =====================================================
    # Excel Import
    # =====================================================

    def import_view(self, request):

        if request.method != "POST":

            return redirect(
                "admin:result_dashboard"
            )

        academic_year = (
            request.POST.get(
                "academic_year"
            ) or ""
        ).strip()

        exam_name = (
            request.POST.get(
                "exam_name"
            ) or ""
        ).strip()

        uploaded_file = (
            request.FILES.get(
                "excel_file"
            )
        )

        if not academic_year or not exam_name:

            messages.error(
                request,
                "Academic Year and Examination are required.",
            )

            return redirect(
                "admin:result_dashboard"
            )

        if not uploaded_file:

            messages.error(
                request,
                "Please choose an Excel (.xlsx/.xlsm) or CSV file.",
            )

            return redirect(
                "admin:result_dashboard"
            )

        try:

            summary = import_excel_file(
                uploaded_file,
                academic_year,
                exam_name,
            )

        except ExcelImportError as exc:

            messages.error(
                request,
                (
                    "Import failed - please fix the file "
                    f"({len(exc.errors)} issue(s) found):"
                ),
            )

            for error in exc.errors[:25]:

                messages.error(
                    request,
                    error,
                )

            if len(exc.errors) > 25:

                messages.error(
                    request,
                    (
                        f"...and "
                        f"{len(exc.errors) - 25} more."
                    ),
                )

        except Exception as exc:

            messages.error(
                request,
                f"Import failed: {exc}",
            )

        else:

            messages.success(
                request,
                (
                    f"Upload successful: "
                    f"{summary['created']} student(s) added, "
                    f"{summary['updated']} updated "
                    f"({summary['total']} total rows processed)."
                ),
            )

        return redirect(
            "admin:result_dashboard"
        )

    # =====================================================
    # Sample Excel
    # =====================================================

    def sample_view(self, request):

        wb = openpyxl.Workbook()

        ws = wb.active

        ws.title = "Results"

        # Simple sample format.
        ws.append([
            "SN",
            "StudentName",
            "Symbol No.",
            "NEPALI",
            "",
            "",
            "ENGLISH",
            "",
            "",
            "GPA",
        ])

        ws.append([
            1,
            "Ram Bahadur",
            "208310001",
            30,
            "C",
            2,
            57,
            "B+",
            3.2,
            2.6,
        ])

        buffer = io.BytesIO()

        wb.save(buffer)

        buffer.seek(0)

        response = HttpResponse(
            buffer.read(),
            content_type=(
                "application/vnd.openxmlformats-"
                "officedocument.spreadsheetml.sheet"
            ),
        )

        response[
            "Content-Disposition"
        ] = (
            'attachment; '
            'filename="Result_Sample.xlsx"'
        )

        return response

    # =====================================================
    # Toggle frontend visibility
    # =====================================================

    def toggle_visibility_view(self, request):

        if request.method != "POST":

            return redirect(
                "admin:result_dashboard"
            )

        settings_obj = ResultSettings.get_solo()

        settings_obj.is_result_visible = (
            not settings_obj.is_result_visible
        )

        settings_obj.save()

        messages.success(
            request,
            (
                "Result checking is now VISIBLE on the frontend."
                if settings_obj.is_result_visible
                else "Result checking is now HIDDEN from the frontend."
            ),
        )

        return redirect(
            "admin:result_dashboard"
        )
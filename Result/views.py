# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status
# from .models import StudentResult
# from .serializers import StudentResultSerializer


# class ResultSearchView(APIView):
#     """
#     Look up a single student's result.
#     GET /api/result/search/?academic_year=2083&exam_name=Final%20Examination&student_class=10&symbol_no=1234567890
#     Faculty is optional (faculty=Science) -- most classes don't need it. It's
#     only required when a class has more than one faculty using the same symbol
#     number, in which case this returns a 409 asking the client to pick one.
#     """

#     def get(self, request):
#         academic_year = request.query_params.get("academic_year") or request.query_params.get("year")
#         exam_name = request.query_params.get("exam_name") or request.query_params.get("exam")
#         student_class = request.query_params.get("student_class") or request.query_params.get("class")
#         symbol_no = request.query_params.get("symbol_no") or request.query_params.get("symbol")
#         faculty = request.query_params.get("faculty")

#         if not (academic_year and exam_name and student_class and symbol_no):
#             return Response(
#                 {"detail": "academic_year, exam_name, student_class and symbol_no are required."},
#                 status=status.HTTP_400_BAD_REQUEST,
#             )

#         matches = StudentResult.objects.filter(
#             academic_year=academic_year,
#             exam_name=exam_name,
#             student_class=student_class,
#             symbol_no__iexact=symbol_no,
#         )
#         if faculty:
#             matches = matches.filter(faculty=faculty)

#         matches = list(matches[:5])

#         if not matches:
#             return Response({"detail": "Result not found."}, status=status.HTTP_404_NOT_FOUND)

#         if len(matches) > 1:
#             faculties = sorted({m.faculty for m in matches if m.faculty})
#             return Response(
#                 {
#                     "detail": "Multiple students share this symbol number in this class. "
#                               "Please also select your Faculty and search again.",
#                     "faculties": faculties,
#                 },
#                 status=status.HTTP_409_CONFLICT,
#             )

#         serializer = StudentResultSerializer(matches[0])
#         return Response(serializer.data)


# class ResultFilterOptionsView(APIView):
#     """
#     Distinct academic years / exam names / classes / faculties already
#     published, used to populate the search form dropdowns.
#     GET /api/result/options/
#     """

#     def get(self, request):
#         years = list(
#             StudentResult.objects.order_by("-academic_year")
#             .values_list("academic_year", flat=True)
#             .distinct()
#         )
#         classes = list(
#             StudentResult.objects.order_by("student_class")
#             .values_list("student_class", flat=True)
#             .distinct()
#         )
#         faculties = list(
#             StudentResult.objects.exclude(faculty="")
#             .order_by("faculty")
#             .values_list("faculty", flat=True)
#             .distinct()
#         )

#         # Only offer exams that actually have published results, so the
#         # search form's default selection can't point at an empty exam.
#         # Keep them in the canonical EXAM_CHOICES order; fall back to the
#         # full choice list when nothing has been imported yet.
#         existing_exams = set(
#             StudentResult.objects.values_list("exam_name", flat=True).distinct()
#         )
#         exams = [choice[0] for choice in StudentResult.EXAM_CHOICES if choice[0] in existing_exams]
#         if not exams:
#             exams = [choice[0] for choice in StudentResult.EXAM_CHOICES]

#         return Response({
#             "academic_years": years,
#             "exams": exams,
#             "classes": classes,
#             "faculties": faculties,
#         })


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import ResultSettings, StudentResult
from .serializers import ResultSettingsSerializer, StudentResultSerializer


class ResultVisibilityView(APIView):
    """
    Whether the admin has switched result-checking on for the frontend.
    GET /api/result/status/
    """

    def get(self, request):
        settings_obj = ResultSettings.get_solo()
        return Response(ResultSettingsSerializer(settings_obj).data)


class ResultSearchView(APIView):

    def get(self, request):

        if not ResultSettings.get_solo().is_result_visible:
            return Response(
                {
                    "detail": "Result checking is currently disabled by the administration.",
                    "is_result_visible": False,
                },
                status=status.HTTP_403_FORBIDDEN,
            )

        academic_year = (
            request.query_params.get("academic_year")
            or request.query_params.get("year")
        )

        exam_name = (
            request.query_params.get("exam_name")
            or request.query_params.get("exam")
        )

        student_class = (
            request.query_params.get("student_class")
            or request.query_params.get("class")
        )

        symbol_no = (
            request.query_params.get("symbol_no")
            or request.query_params.get("symbol")
        )

        faculty = request.query_params.get(
            "faculty"
        )

        if not (
            academic_year
            and exam_name
            and student_class
            and symbol_no
        ):
            return Response(
                {
                    "detail": (
                        "academic_year, exam_name, "
                        "student_class and symbol_no "
                        "are required."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        matches = StudentResult.objects.filter(
            academic_year=academic_year,
            exam_name=exam_name,
            student_class=student_class,
            symbol_no__iexact=symbol_no,
        ).prefetch_related("subjects")

        if faculty:
            matches = matches.filter(
                faculty=faculty
            )

        matches = list(matches[:5])

        if not matches:

            return Response(
                {
                    "detail": "Result not found."
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        if len(matches) > 1:

            faculties = sorted({
                result.faculty
                for result in matches
                if result.faculty
            })

            return Response(
                {
                    "detail": (
                        "Multiple students share this "
                        "symbol number in this class. "
                        "Please also select Faculty."
                    ),
                    "faculties": faculties,
                },
                status=status.HTTP_409_CONFLICT,
            )

        serializer = StudentResultSerializer(
            matches[0]
        )

        return Response(
            serializer.data
        )


class ResultFilterOptionsView(APIView):

    def get(self, request):

        years = list(
            StudentResult.objects
            .order_by("-academic_year")
            .values_list(
                "academic_year",
                flat=True,
            )
            .distinct()
        )

        classes = list(
            StudentResult.objects
            .order_by("student_class")
            .values_list(
                "student_class",
                flat=True,
            )
            .distinct()
        )

        faculties = list(
            StudentResult.objects
            .exclude(faculty="")
            .order_by("faculty")
            .values_list(
                "faculty",
                flat=True,
            )
            .distinct()
        )

        existing_exams = set(
            StudentResult.objects
            .values_list(
                "exam_name",
                flat=True,
            )
            .distinct()
        )

        exams = [
            choice[0]
            for choice in StudentResult.EXAM_CHOICES
            if choice[0] in existing_exams
        ]

        if not exams:

            exams = [
                choice[0]
                for choice in StudentResult.EXAM_CHOICES
            ]

        return Response({
            "academic_years": years,
            "exams": exams,
            "classes": classes,
            "faculties": faculties,
        })
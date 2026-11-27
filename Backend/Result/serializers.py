# from rest_framework import serializers
# from .models import StudentResult, SubjectMark
# from .utils import grade_for_percentage, summarize_subjects, to_number


# class SubjectMarkSerializer(serializers.ModelSerializer):
#     percentage = serializers.SerializerMethodField()
#     grade = serializers.SerializerMethodField()
#     grade_point = serializers.SerializerMethodField()

#     class Meta:
#         model = SubjectMark
#         fields = [
#             "subject_name",
#             "full_marks",
#             "pass_marks",
#             "theory_marks",
#             "practical_marks",
#             "obtained_marks",
#             "percentage",
#             "grade",
#             "grade_point",
#         ]

#     def _percentage(self, obj):
#         value = to_number(obj.obtained_marks)
#         if value is None or not obj.full_marks:
#             return None
#         return round(value / obj.full_marks * 100, 2)

#     def get_percentage(self, obj):
#         return self._percentage(obj)

#     def get_grade(self, obj):
#         pct = self._percentage(obj)
#         return grade_for_percentage(pct)[0] if pct is not None else None

#     def get_grade_point(self, obj):
#         pct = self._percentage(obj)
#         return grade_for_percentage(pct)[1] if pct is not None else None


# class StudentResultSerializer(serializers.ModelSerializer):
#     subjects = SubjectMarkSerializer(many=True, read_only=True)
#     total_obtained = serializers.SerializerMethodField()
#     total_full = serializers.SerializerMethodField()
#     percentage = serializers.SerializerMethodField()
#     gpa = serializers.SerializerMethodField()
#     result_status = serializers.SerializerMethodField()

#     class Meta:
#         model = StudentResult
#         fields = [
#             "id",
#             "academic_year",
#             "exam_name",
#             "student_class",
#             "faculty",
#             "section",
#             "symbol_no",
#             "student_name",
#             "remarks",
#             "subjects",
#             "total_obtained",
#             "total_full",
#             "percentage",
#             "gpa",
#             "result_status",
#         ]

#     def _summary(self, obj):
#         cache = getattr(obj, "_result_summary_cache", None)
#         if cache is None:
#             cache = summarize_subjects(list(obj.subjects.all()))
#             obj._result_summary_cache = cache
#         return cache

#     def get_total_obtained(self, obj):
#         return self._summary(obj)["total_obtained"]

#     def get_total_full(self, obj):
#         return self._summary(obj)["total_full"]

#     def get_percentage(self, obj):
#         return self._summary(obj)["percentage"]

#     def get_gpa(self, obj):
#         return self._summary(obj)["gpa"]

#     def get_result_status(self, obj):
#         return self._summary(obj)["result_status"]

# from rest_framework import serializers

# from .models import StudentResult, SubjectMark


# class SubjectMarkSerializer(serializers.ModelSerializer):

#     # Keep the API name "grade_point" if your frontend already expects it.
#     # It simply returns the value stored in SubjectMark.gpa.
#     grade_point = serializers.CharField(
#         source="gpa",
#         read_only=True
#     )

#     class Meta:
#         model = SubjectMark

#         fields = [
#             "subject_name",
#             "full_marks",
#             "pass_marks",

#             "theory_marks",
#             "practical_marks",

#             "obtained_marks",

#             "grade",

#             "gpa",
#             "grade_point",
#         ]


# class StudentResultSerializer(serializers.ModelSerializer):

#     subjects = SubjectMarkSerializer(
#         many=True,
#         read_only=True
#     )

#     class Meta:
#         model = StudentResult

#         fields = [
#             "id",

#             "academic_year",
#             "exam_name",

#             "student_class",
#             "faculty",
#             "section",

#             "symbol_no",
#             "student_name",

#             "remarks",

#             # Overall GPA directly from Excel
#             "gpa",

#             "subjects",
#         ]


from rest_framework import serializers

from .models import ResultSettings, StudentResult, SubjectMark


class ResultSettingsSerializer(serializers.ModelSerializer):

    class Meta:
        model = ResultSettings
        fields = ["is_result_visible"]


class SubjectMarkSerializer(serializers.ModelSerializer):

    class Meta:
        model = SubjectMark

        fields = [
            "subject_name",

            # "obtained_marks",
            "subject_type",
            "credit_hours",
            "grade",
            "gpa",

            # "theory_marks",
            # "practical_marks",

            # "full_marks",
            # "pass_marks",
        ]


class StudentResultSerializer(serializers.ModelSerializer):

    subjects = SubjectMarkSerializer(
        many=True,
        read_only=True
    )

    # PASS/NG. A student fails the moment ANY subject's grade is "NG"
    # -- that grade already comes straight from Excel, so this is just
    # a lookup, not a recalculation. Returns None when the student has
    # no subjects at all (nothing to judge).
    result_status = serializers.SerializerMethodField()

    class Meta:
        model = StudentResult

        fields = [
            "id",
            "academic_year",
            "exam_name",
            "student_class",
            "faculty",
            "section",
            "symbol_no",
            "student_name",

            # Directly from Excel
            "gpa",
            "result_status",

            "remarks",

            "subjects",
        ]

    def get_result_status(self, obj):
        subjects = list(obj.subjects.all())

        if not subjects:
            return None

        has_ng = any(
            (subject.grade or "").strip().upper() == "NG"
            for subject in subjects
        )

        return "NG" if has_ng else "PASS"


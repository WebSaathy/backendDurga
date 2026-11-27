# from django.core.exceptions import ValidationError
# from django.db import models


# class StudentResult(models.Model):
#     EXAM_CHOICES = [
#         ("First Term", "First Term"),
#         ("Second Term", "Second Term"),
#         ("Final Examination", "Final Examination"),
#     ]

#     academic_year = models.CharField(max_length=10, help_text="e.g. 2083")
#     exam_name = models.CharField(max_length=50, choices=EXAM_CHOICES, default="Final Examination")
#     student_class = models.CharField(max_length=10, help_text="e.g. 10")
#     faculty = models.CharField(
#         max_length=100, blank=True, default="",
#         help_text="e.g. Science, Management, Humanities -- mainly for Class 11/12. "
#                    "Leave blank for classes with no faculty stream.",
#     )
#     section = models.CharField(max_length=10, blank=True, default="")
#     symbol_no = models.CharField(
#         max_length=10,
#         help_text="Symbol number, up to 10 characters, letters and digits allowed (e.g. 1234567890 or ABC0012345).",
#     )
#     student_name = models.CharField(max_length=150)
#     remarks = models.CharField(max_length=250, blank=True, default="")
#     created_at = models.DateTimeField(auto_now_add=True)

#     class Meta:
#         # Symbol numbers are unique per class+faculty (a faculty-less class is
#         # its own bucket via faculty=""), not globally per class -- e.g. Symbol 1
#         # in Science and Symbol 1 in Management, same class, are different students.
#         unique_together = ("academic_year", "exam_name", "student_class", "faculty", "symbol_no")
#         ordering = ["student_class", "faculty", "symbol_no"]

#     def clean(self):
#         if not self.faculty and not self.section:
#             raise ValidationError("Provide at least Faculty or Section.")

#     def __str__(self):
#         return f"{self.student_name} - Symbol {self.symbol_no} ({self.student_class}, {self.academic_year})"


# # class SubjectMark(models.Model):
# #     result = models.ForeignKey(StudentResult, related_name="subjects", on_delete=models.CASCADE)
# #     subject_name = models.CharField(max_length=100)
# #     full_marks = models.PositiveIntegerField(default=100)
# #     pass_marks = models.PositiveIntegerField(default=40)
# #     theory_marks = models.CharField(
# #         max_length=20, blank=True, default="",
# #         help_text="Optional -- only for subjects with a separate theory component.",
# #     )
# #     practical_marks = models.CharField(
# #         max_length=20, blank=True, default="",
# #         help_text="Optional -- only for subjects with a separate practical component.",
# #     )
# #     obtained_marks = models.CharField(
# #         max_length=20, blank=True, default="",
# #         help_text="Total marks, exactly as entered in Excel/admin (e.g. 78 or A+, not "
# #                    "required to be numeric). Auto-filled from Theory + Practical when "
# #                    "both of those are numeric and this is left blank.",
# #     )

# #     def __str__(self):
# #         return f"{self.subject_name}: {self.obtained_marks}/{self.full_marks}"
# from django.core.exceptions import ValidationError
# from django.db import models


# class StudentResult(models.Model):
#     EXAM_CHOICES = [
#         ("First Term", "First Term"),
#         ("Second Term", "Second Term"),
#         ("Final Examination", "Final Examination"),
#     ]

#     academic_year = models.CharField(
#         max_length=10,
#         help_text="e.g. 2083"
#     )

#     exam_name = models.CharField(
#         max_length=50,
#         choices=EXAM_CHOICES,
#         default="Final Examination"
#     )

#     student_class = models.CharField(
#         max_length=10,
#         help_text="e.g. 10"
#     )

#     faculty = models.CharField(
#         max_length=100,
#         blank=True,
#         default="",
#         help_text="e.g. Science, Management, Humanities"
#     )

#     section = models.CharField(
#         max_length=10,
#         blank=True,
#         default=""
#     )

#     symbol_no = models.CharField(
#         max_length=20,
#         help_text="Student symbol number"
#     )

#     student_name = models.CharField(
#         max_length=150
#     )

#     # IMPORTANT:
#     # Overall GPA is imported directly from Excel.
#     # Django does NOT calculate it.
#     gpa = models.CharField(
#         max_length=20,
#         blank=True,
#         default="",
#         help_text="Overall GPA exactly as provided in Excel."
#     )

#     remarks = models.CharField(
#         max_length=250,
#         blank=True,
#         default=""
#     )

#     created_at = models.DateTimeField(
#         auto_now_add=True
#     )

#     class Meta:
#         unique_together = (
#             "academic_year",
#             "exam_name",
#             "student_class",
#             "faculty",
#             "symbol_no",
#         )

#         ordering = [
#             "student_class",
#             "faculty",
#             "symbol_no",
#         ]

#     def __str__(self):
#         return (
#             f"{self.student_name} - "
#             f"Symbol {self.symbol_no} "
#             f"({self.student_class}, {self.academic_year})"
#         )


# class SubjectMark(models.Model):

#     result = models.ForeignKey(
#         StudentResult,
#         related_name="subjects",
#         on_delete=models.CASCADE
#     )

#     subject_name = models.CharField(
#         max_length=100
#     )

#     # These are all imported exactly as they appear in Excel.
#     obtained_marks = models.CharField(
#         max_length=20,
#         blank=True,
#         default="",
#         help_text="Obtained marks exactly as provided in Excel."
#     )

#     grade = models.CharField(
#         max_length=20,
#         blank=True,
#         default="",
#         help_text="Grade exactly as provided in Excel."
#     )

#     # Subject GPA / Grade Point
#     gpa = models.CharField(
#         max_length=20,
#         blank=True,
#         default="",
#         help_text="Subject GPA/Grade Point exactly as provided in Excel."
#     )

#     full_marks = models.CharField(
#         max_length=20,
#         blank=True,
#         default="",
#         help_text="Full marks exactly as provided in Excel."
#     )

#     pass_marks = models.CharField(
#         max_length=20,
#         blank=True,
#         default="",
#         help_text="Pass marks exactly as provided in Excel."
#     )

#     theory_marks = models.CharField(
#         max_length=20,
#         blank=True,
#         default="",
#         help_text="Theory marks, if applicable."
#     )

#     practical_marks = models.CharField(
#         max_length=20,
#         blank=True,
#         default="",
#         help_text="Practical marks, if applicable."
#     )

#     def __str__(self):
#         return (
#             f"{self.subject_name}: "
#             f"{self.obtained_marks} "
#             f"({self.grade}, {self.gpa})"
#         )


from django.db import models


class StudentResult(models.Model):

    EXAM_CHOICES = [
        ("First Term", "First Term"),
        ("Second Term", "Second Term"),
        ("Final Examination", "Final Examination"),
    ]

    academic_year = models.CharField(
        max_length=10,
        help_text="e.g. 2083"
    )

    exam_name = models.CharField(
        max_length=50,
        choices=EXAM_CHOICES,
        default="Final Examination"
    )

    student_class = models.CharField(
        max_length=10,
        help_text="e.g. 10"
    )

    faculty = models.CharField(
        max_length=100,
        blank=True,
        default=""
    )

    section = models.CharField(
        max_length=20,
        blank=True,
        default=""
    )

    symbol_no = models.CharField(
        max_length=20
    )

    student_name = models.CharField(
        max_length=150
    )

    # IMPORTANT:
    # This is the GPA already present in Excel.
    # It is NOT calculated by Django.
    gpa = models.CharField(
        max_length=30,
        blank=True,
        default=""
    )

    # Number of NG (failed) subjects, read directly from the sheet's
    # own "NG" column when present. Result status (PASS/NG) is derived
    # from this count in the serializer -- Django never recomputes it
    # from individual subject grades.
    ng_count = models.CharField(
        max_length=20,
        blank=True,
        default=""
    )

    remarks = models.CharField(
        max_length=250,
        blank=True,
        default=""
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        unique_together = (
            "academic_year",
            "exam_name",
            "student_class",
            "faculty",
            "symbol_no",
        )

        ordering = [
            "student_class",
            "faculty",
            "symbol_no",
        ]

    def __str__(self):
        return (
            f"{self.student_name} - "
            f"Symbol {self.symbol_no} "
            f"({self.student_class}, {self.academic_year})"
        )


class SubjectMark(models.Model):

    result = models.ForeignKey(
        StudentResult,
        related_name="subjects",
        on_delete=models.CASCADE
    )

    subject_name = models.CharField(
        max_length=100
    )

    # Stored exactly as supplied by Excel.
    obtained_marks = models.CharField(
        max_length=30,
        blank=True,
        default=""
    )

    # Stored exactly as supplied by Excel.
    grade = models.CharField(
        max_length=30,
        blank=True,
        default=""
    )

    # Stored exactly as supplied by Excel.
    gpa = models.CharField(
        max_length=30,
        blank=True,
        default=""
    )

    # The uploaded Excel ledgers no longer include a Credit Hour
    # column, so every subject is assumed to carry 4 credit hours
    # unless an admin overrides it for a specific subject.
    credit_hours = models.PositiveSmallIntegerField(
        default=4,
        help_text="Credit hours for this subject. Excel no longer "
                   "provides this column, so it defaults to 4.",
    )

    # Same idea as credit_hours: most ledgers don't label subjects as
    # Compulsory/Optional at all, so this defaults to "Compulsory"
    # unless Excel provides a Type column, or the subject's own header
    # is clearly an optional group (e.g. "OPT.I").
    SUBJECT_TYPE_CHOICES = [
        ("Compulsory", "Compulsory"),
        ("Optional", "Optional"),
    ]

    subject_type = models.CharField(
        max_length=20,
        choices=SUBJECT_TYPE_CHOICES,
        default="Compulsory",
        help_text="Compulsory or Optional. Defaults to Compulsory "
                   "when Excel doesn't specify it.",
    )

    # Optional fields if the Excel file has separate
    # theory/practical marks.
    # theory_marks = models.CharField(
    #     max_length=30,
    #     blank=True,
    #     default=""
    # )

    # practical_marks = models.CharField(
    #     max_length=30,
    #     blank=True,
    #     default=""
    # )

    # Kept for compatibility/admin.
    # These are NOT used for calculation.
    # full_marks = models.CharField(
    #     max_length=30,
    #     blank=True,
    #     default=""
    # )

    # pass_marks = models.CharField(
    #     max_length=30,
    #     blank=True,
    #     default=""
    # )

    def __str__(self):
        return (
            f"{self.subject_name}: "
            f"{self.obtained_marks} / "
            f"{self.grade} / "
            f"{self.gpa}"
        )


class ResultSettings(models.Model):
    """
    Singleton switch controlled from the admin dashboard. When turned
    off, the frontend hides the "Check Result" navbar button and the
    search API stops serving results -- used e.g. before a board result
    is officially released.
    """

    is_result_visible = models.BooleanField(
        default=True,
        help_text="When off, the frontend hides the Check Result button "
                   "and result lookups are disabled.",
    )

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Result Visibility Setting"
        verbose_name_plural = "Result Visibility Setting"

    def __str__(self):
        return "Result shown on frontend" if self.is_result_visible else "Result hidden from frontend"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        pass

    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


# from django.db import models
# from googletrans import Translator
# # Create your models here.
# class LearningResources(models.Model):
#     Class = models.CharField(max_length=10)
#     Title = models.CharField(max_length=100)
#     pdf_file = models.FileField(upload_to="LearningResources/pdfs/")
    
    
# class Evaluation_And_Grading(models.Model):
#     Title = models.CharField(max_length=50)
#     Discription=models.TextField()
#     pdf_file = models.FileField(upload_to="EvaluationGrading/pdfs/")
    
# # models.py
# from django.db import models
# from googletrans import Translator

# # Helper mixin to keep translation logic DRY
# class TranslateMixin:
#     def translate_fields(self, mapping):
#         """
#         mapping: dict of { 'field_en_name': 'field_ne_name', ... }
#         Translates en -> ne only if en exists and ne is empty.
#         """
#         translator = Translator()
#         try:
#             for en_field, ne_field in mapping.items():
#                 en_val = getattr(self, en_field, None)
#                 ne_val = getattr(self, ne_field, None)
#                 if en_val and not ne_val:
#                     translated = translator.translate(en_val, src='en', dest='ne').text
#                     setattr(self, ne_field, translated)
#         except Exception as e:
#             # don't break save on translation failure; print/log instead
#             print(f"Translation Error ({self.__class__.__name__}):", e)


# class Academic(models.Model, TranslateMixin):
#     """
#     Top-level academic category (e.g. Primary, Secondary).
#     """
#     title_en = models.CharField("Title (EN)", max_length=120, unique=True)
#     title_ne = models.CharField("Title (NE)", max_length=120, blank=True)

#     class Meta:
#         verbose_name = "Academic"
#         verbose_name_plural = "Academics"

#     def __str__(self):
#         return self.title_en

#     def save(self, *args, **kwargs):
#         self.translate_fields({'title_en': 'title_ne'})
#         super().save(*args, **kwargs)


# class AcademicDetail(models.Model, TranslateMixin):
#     """
#     Details for an Academic (one Academic can have multiple detail entries).
#     Contains image and a longer description.
#     """
#     academic = models.ForeignKey(
#         Academic, on_delete=models.CASCADE, related_name='details'
#     )
#     image = models.ImageField(upload_to='academics/', blank=True, null=True)
#     description_en = models.TextField("Description (EN)", blank=True)
#     description_ne = models.TextField("Description (NE)", blank=True)
#     order = models.PositiveIntegerField(default=0, help_text="Ordering for display")

#     class Meta:
#         ordering = ['order']
#         verbose_name = "Academic Detail"
#         verbose_name_plural = "Academic Details"

#     def __str__(self):
#         return f"{self.academic.title_en} - Detail #{self.pk or 'new'}"

#     def save(self, *args, **kwargs):
#         self.translate_fields({'description_en': 'description_ne'})
#         super().save(*args, **kwargs)


# class AcademicHead(models.Model, TranslateMixin):
#     """
#     A header/title inside an AcademicDetail. Example: 'Facilities', 'Subjects'.
#     One AcademicDetail can have many heads.
#     """
#     detail = models.ForeignKey(
#         AcademicDetail, on_delete=models.CASCADE, related_name='heads'
#     )
#     header_en = models.CharField("Header (EN)", max_length=200)
#     header_ne = models.CharField("Header (NE)", max_length=200, blank=True)
#     order = models.PositiveIntegerField(default=0)

#     class Meta:
#         ordering = ['order']
#         verbose_name = "Academic Head"
#         verbose_name_plural = "Academic Heads"

#     def __str__(self):
#         return self.header_en

#     def save(self, *args, **kwargs):
#         self.translate_fields({'header_en': 'header_ne'})
#         super().save(*args, **kwargs)


# class AcademicPoint(models.Model, TranslateMixin):
#     """
#     Each point (li) under a header. One header has many points.
#     """
#     head = models.ForeignKey(
#         AcademicHead, on_delete=models.CASCADE, related_name='points'
#     )
#     text_en = models.CharField("Point (EN)", max_length=400)
#     text_ne = models.CharField("Point (NE)", max_length=400, blank=True)
#     order = models.PositiveIntegerField(default=0)

#     class Meta:
#         ordering = ['order']
#         verbose_name = "Academic Point"
#         verbose_name_plural = "Academic Points"

#     def __str__(self):
#         # keep concise for admin lists
#         return (self.text_en[:50] + '...') if len(self.text_en) > 50 else self.text_en

#     def save(self, *args, **kwargs):
#         self.translate_fields({'text_en': 'text_ne'})
#         super().save(*args, **kwargs)



# from django.db import models
# from googletrans import Translator

# # Helper mixin for EN→NE translation
# class TranslateMixin:
#     def translate_fields(self, mapping):
#         """
#         mapping: dict of { 'field_en_name': 'field_ne_name', ... }
#         Translates en -> ne only if en exists and ne is empty.
#         """
#         translator = Translator()
#         try:
#             for en_field, ne_field in mapping.items():
#                 en_val = getattr(self, en_field, None)
#                 ne_val = getattr(self, ne_field, None)
#                 if en_val and not ne_val:
#                     translated = translator.translate(en_val, src='en', dest='ne').text
#                     setattr(self, ne_field, translated)
#         except Exception as e:
#             print(f"Translation Error ({self.__class__.__name__}):", e)


# class LearningResources(models.Model):
#     Class = models.CharField(max_length=10)
#     Title = models.CharField(max_length=100)
#     pdf_file = models.FileField(upload_to="LearningResources/pdfs/")
    
    
# class Evaluation_And_Grading(models.Model):
#     Title = models.CharField(max_length=50)
#     Discription=models.TextField()
#     pdf_file = models.FileField(upload_to="EvaluationGrading/pdfs/")




from django.db import models
from django.db.models import Max
from googletrans import Translator
import logging

logger = logging.getLogger(__name__)


class TranslateMixin:
    """
    Translate EN -> NE for mapped fields when NE field is empty.
    Uses googletrans (best for dev/proof-of-concept). Replace with
    an official translation API for production.
    """
    def translate_fields(self, mapping, src="en", dest="ne"):
        translator = Translator()
        try:
            for en_field, ne_field in mapping.items():
                en_val = getattr(self, en_field, None)
                ne_val = getattr(self, ne_field, None)
                if en_val and not ne_val:
                    translated = translator.translate(en_val, src=src, dest=dest).text
                    setattr(self, ne_field, translated)
        except Exception as e:
            # Do not stop saving on translation failure
            logger.exception("TranslateMixin error: %s", e)


def to_nepali_number(num):
    """
    Convert an integer (or numeric string) to Nepali digits.
    Example: 12 -> "१२"
    """
    nepali_digits = "०१२३४५६७८९"
    s = str(num)
    return "".join(nepali_digits[int(ch)] if ch.isdigit() else ch for ch in s)


class LearningResources(models.Model, TranslateMixin):
    """
    Learning resources (e.g. class-wise PDFs / notes).
    Fields:
      - id (default PK)
      - sn_en, sn_ne (display serial numbers)
      - class_name_en/ne
      - title_en/ne
      - description_en/ne
      - pdf_file
      - created_at, updated_at
    """
    sn_en = models.PositiveIntegerField("S.N (EN)", blank=True, null=True,
                                        help_text="Optional display serial number (English). Auto-assigned if empty.")
    sn_ne = models.CharField("S.N (NE)", max_length=32, blank=True,
                             help_text="Nepali digits for S.N (auto-filled from sn_en).")

    class_name_en = models.CharField("Class Name (EN)", max_length=50)
    class_name_ne = models.CharField("Class Name (NE)", max_length=50, blank=True)

    title_en = models.CharField("Title (EN)", max_length=255)
    title_ne = models.CharField("Title (NE)", max_length=255, blank=True)

    description_en = models.TextField("Description (EN)", blank=True)
    description_ne = models.TextField("Description (NE)", blank=True)

    pdf_file = models.FileField(upload_to="LearningResources/pdfs/", blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Learning Resource"
        verbose_name_plural = "Learning Resources"
        ordering = ["sn_en", "-created_at"]

    def __str__(self):
        return f"{self.class_name_en} — {self.title_en}"

    def _auto_assign_sn(self):
        # Only assign if sn_en is empty. Use max existing sn_en + 1.
        if not self.sn_en:
            max_sn = LearningResources.objects.aggregate(max_sn=Max("sn_en"))["max_sn"] or 0
            self.sn_en = max_sn + 1

    def save(self, *args, **kwargs):
        # 1) Auto-assign S.N in EN if not provided (best-effort; race conditions possible)
        if self.pk is None and not self.sn_en:
            try:
                self._auto_assign_sn()
            except Exception:
                logger.exception("Failed to auto-assign sn_en; leaving blank.")

        # 2) Translate textual fields EN -> NE if NE fields blank
        self.translate_fields({
            "class_name_en": "class_name_ne",
            "title_en": "title_ne",
            "description_en": "description_ne",
        })

        # 3) Fill sn_ne from sn_en if missing
        if self.sn_en and not self.sn_ne:
            try:
                self.sn_ne = to_nepali_number(self.sn_en)
            except Exception:
                logger.exception("Failed to convert sn_en to sn_ne")

        super().save(*args, **kwargs)


class  Evaluation_And_Grading(models.Model, TranslateMixin):
    """
    Evaluation & Grading documents / notices.
    Fields:
      - sn_en / sn_ne
      - title_en/ne
      - description_en/ne
      - pdf_file
      - published_at, created_at
    """
    sn_en = models.PositiveIntegerField("S.N (EN)", blank=True, null=True,
                                        help_text="Optional display serial number (English). Auto-assigned if empty.")
    sn_ne = models.CharField("S.N (NE)", max_length=32, blank=True,
                             help_text="Nepali digits for S.N (auto-filled from sn_en).")

    title_en = models.CharField("Title (EN)", max_length=255)
    title_ne = models.CharField("Title (NE)", max_length=255, blank=True)

    description_en = models.TextField("Description (EN)", blank=True)
    description_ne = models.TextField("Description (NE)", blank=True)

    pdf_file = models.FileField(upload_to="EvaluationGrading/pdfs/", blank=True, null=True)

    published_at = models.DateTimeField("Published at", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Evaluation & Grading"
        verbose_name_plural = "Evaluations & Gradings"
        ordering = ["sn_en", "-created_at"]

    def __str__(self):
        return self.title_en

    def _auto_assign_sn(self):
        if not self.sn_en:
            max_sn =  Evaluation_And_Grading.objects.aggregate(max_sn=Max("sn_en"))["max_sn"] or 0
            self.sn_en = max_sn + 1

    def save(self, *args, **kwargs):
        # Auto assign S.N if missing (best-effort)
        if self.pk is None and not self.sn_en:
            try:
                self._auto_assign_sn()
            except Exception:
                logger.exception("Failed to auto-assign sn_en for EvaluationAndGrading")

        # Translate text fields
        self.translate_fields({
            "title_en": "title_ne",
            "description_en": "description_ne",
        })

        # Convert sn_en to nepali digits
        if self.sn_en and not self.sn_ne:
            try:
                self.sn_ne = to_nepali_number(self.sn_en)
            except Exception:
                logger.exception("Failed to convert sn_en to sn_ne for EvaluationAndGrading")

        super().save(*args, **kwargs)
class AcademicPrograms(models.Model, TranslateMixin):
    """
    Top-level academic category (e.g. Primary, Secondary)
    with its description and automatic translation.
    """
    title_en = models.CharField("Title (EN)", max_length=120, unique=True)
    title_ne = models.CharField("Title (NE)", max_length=120, blank=True)

    description_en = models.TextField("Description (EN)", blank=True)
    description_ne = models.TextField("Description (NE)", blank=True)

    image = models.ImageField(upload_to='academics/', blank=True, null=True)
    order = models.PositiveIntegerField(default=0, help_text="Ordering for display")

    class Meta:
        verbose_name = "Academic Program"
        verbose_name_plural = "Academic Programs"
        ordering = ['order']

    def __str__(self):
        return self.title_en

    def save(self, *args, **kwargs):
        # Translate title and description if NE fields are empty
        self.translate_fields({
            'title_en': 'title_ne',
            'description_en': 'description_ne'
        })
        super().save(*args, **kwargs)


class AcademicHead(models.Model, TranslateMixin):
    """
    Header/title under Academic (e.g. 'Facilities', 'Subjects')
    """
    academic = models.ForeignKey(
        AcademicPrograms, on_delete=models.CASCADE, related_name='heads'
    )
    header_en = models.CharField("Header (EN)", max_length=200)
    header_ne = models.CharField("Header (NE)", max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name = "Academic Detail"
        verbose_name_plural = "Academic Details"

    def __str__(self):
        return self.header_en

    def save(self, *args, **kwargs):
        self.translate_fields({'header_en': 'header_ne'})
        super().save(*args, **kwargs)


class AcademicPoint(models.Model, TranslateMixin):
    """
    Each point (li) under a header
    """
    head = models.ForeignKey(
        AcademicHead, on_delete=models.CASCADE, related_name='points'
    )
    text_en = models.CharField("Point (EN)", max_length=400)
    text_ne = models.CharField("Point (NE)", max_length=400, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name = "Academic Point"
        verbose_name_plural = "Academic Points"

    def __str__(self):
        return (self.text_en[:50] + '...') if len(self.text_en) > 50 else self.text_en

    def save(self, *args, **kwargs):
        self.translate_fields({'text_en': 'text_ne'})
        super().save(*args, **kwargs)
# from django.db import models

# # Create your models here.
# class Notitce(models.Model):
#     title = models.CharField(max_length=200)
#     content = models.TextField()
#     Nepali_date = models.CharField(max_length=30)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.title
    
# class LatestUpdate(models.Model):
#     title = models.CharField(max_length=200)
#     content = models.TextField()
#     Nepali_date = models.CharField(max_length=30)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.title
    
# class NewsAndEvents(models.Model):
#     title = models.CharField(max_length=200)
#     subTitle = models.CharField(max_length=300)
#     Nepali_date = models.CharField(max_length=30)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.title
    
# class NewsAndEventsParagraph(models.Model):
#     news_event = models.ForeignKey(NewsAndEvents, related_name='paragraphs', on_delete=models.CASCADE)
#     paragraph = models.TextField()

#     def __str__(self):
#         return f"Paragraph for {self.news_event.title}"
    
    
# class AcademicCalendar(models.Model):
#     title = models.CharField(max_length=200)
#     pdf_file = models.FileField(upload_to='academic_calendars/')
#     def __str__(self):
#         return self.title
    
    
# class BusRoute(models.Model):
#     Route_Area = models.CharField(max_length=100)
#     Pickup_Point = models.CharField(max_length=100)
#     Pickup_Time = models.CharField(max_length=50)
#     Return_TIme = models.CharField(max_length=50)
#     Bus_No = models.CharField(max_length=20)
#     pdf_file = models.FileField(upload_to='bus_routes/',blank=True, null=True)
#     def __str__(self):
#         return self.Route_Area



# models.py
from django.db import models
from django.db.models import Max
from googletrans import Translator
import logging

logger = logging.getLogger(__name__)


class TranslateMixin:
    """
    Simple EN -> NE translator using googletrans.
    Only translates when the target NE field is empty.
    NOTE: googletrans is fine for dev/proof-of-concept. For production use
    an official translation API (Google Cloud Translate, AWS Translate, etc.).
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
            logger.exception("TranslateMixin error: %s", e)


def to_nepali_number(num):
    nepali_digits = "०१२३४५६७८९"
    s = str(num)
    return "".join(nepali_digits[int(ch)] if ch.isdigit() else ch for ch in s)


class Notice(models.Model, TranslateMixin):
    title_en = models.CharField("Title (EN)", max_length=200)
    title_ne = models.CharField("Title (NE)", max_length=200, blank=True)

    content_en = models.TextField("Content (EN)", blank=True)
    content_ne = models.TextField("Content (NE)", blank=True)

    nepali_date_en = models.CharField("Nepali Date (EN)", max_length=30, blank=True)
    nepali_date_ne = models.CharField("Nepali Date (NE)", max_length=30, blank=True)
    pdf_file = models.FileField(upload_to='Notices/')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title_en

    def save(self, *args, **kwargs):
        self.translate_fields({
            "title_en": "title_ne",
            "content_en": "content_ne",
            "nepali_date_en": "nepali_date_ne",
        })
        super().save(*args, **kwargs)


class LatestUpdate(models.Model, TranslateMixin):
    title_en = models.CharField("Title (EN)", max_length=200)
    title_ne = models.CharField("Title (NE)", max_length=200, blank=True)

    content_en = models.TextField("Content (EN)", blank=True)
    content_ne = models.TextField("Content (NE)", blank=True)

    nepali_date_en = models.CharField("Nepali Date (EN)", max_length=30, blank=True)
    nepali_date_ne = models.CharField("Nepali Date (NE)", max_length=30, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title_en

    def save(self, *args, **kwargs):
        self.translate_fields({
            "title_en": "title_ne",
            "content_en": "content_ne",
            "nepali_date_en": "nepali_date_ne",
        })
        super().save(*args, **kwargs)


class NewsAndEvents(models.Model, TranslateMixin):
    title_en = models.CharField("Title (EN)", max_length=200)
    title_ne = models.CharField("Title (NE)", max_length=200, blank=True)

    subtitle_en = models.CharField("SubTitle (EN)", max_length=300, blank=True)
    subtitle_ne = models.CharField("SubTitle (NE)", max_length=300, blank=True)
    Author_en =models.CharField("Author (EN)",max_length=50)
    Author_ne = models.CharField("Author (NE)",max_length=80)
    image = models.ImageField(upload_to="NewsandEvents")
    nepali_date_en = models.CharField("Nepali Date (EN)", max_length=30, blank=True)
    nepali_date_ne = models.CharField("Nepali Date (NE)", max_length=30, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title_en

    def save(self, *args, **kwargs):
        self.translate_fields({
            "title_en": "title_ne",
            "subtitle_en": "subtitle_ne",
            "Author_en":"Author_ne",
            "nepali_date_en": "nepali_date_ne",
        })
        super().save(*args, **kwargs)


class NewsAndEventsParagraph(models.Model, TranslateMixin):
    news_event = models.ForeignKey(NewsAndEvents, related_name='paragraphs', on_delete=models.CASCADE)
    paragraph_en = models.TextField("Paragraph (EN)", blank=True)
    paragraph_ne = models.TextField("Paragraph (NE)", blank=True)

    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"Paragraph for {self.news_event.title_en}"

    def save(self, *args, **kwargs):
        self.translate_fields({
            "paragraph_en": "paragraph_ne",
        })
        super().save(*args, **kwargs)


class AcademicCalendar(models.Model, TranslateMixin):
    title_en = models.CharField("Title (EN)", max_length=200)
    title_ne = models.CharField("Title (NE)", max_length=200, blank=True)
    pdf_file = models.FileField(upload_to='academic_calendars/')

    def __str__(self):
        return self.title_en

    def save(self, *args, **kwargs):
        self.translate_fields({
            "title_en": "title_ne",
        })
        super().save(*args, **kwargs)


class BusRoute(models.Model, TranslateMixin):
    route_no_en = models.CharField("Route No (EN)", max_length=25)
    route_no_ne = models.CharField("Route non (NE)", max_length=125, blank=True)
    route_area_en = models.CharField("Route Area (EN)", max_length=100)
    route_area_ne = models.CharField("Route Area (NE)", max_length=100, blank=True)

    pickup_point_en = models.CharField("Pickup Point (EN)", max_length=100)
    pickup_point_ne = models.CharField("Pickup Point (NE)", max_length=100, blank=True)

    pickup_time_en = models.CharField("Pickup Time (EN)", max_length=50, blank=True)
    pickup_time_ne = models.CharField("Pickup Time (NE)", max_length=50, blank=True)

    return_time_en = models.CharField("Return Time (EN)", max_length=50, blank=True)
    return_time_ne = models.CharField("Return Time (NE)", max_length=50, blank=True)

    bus_no_en = models.CharField("Bus No (EN)", max_length=20, blank=True)
    bus_no_ne = models.CharField("Bus No (NE)", max_length=20, blank=True)

    pdf_file = models.FileField(upload_to='bus_routes/', blank=True, null=True)

    def __str__(self):
        return self.route_area_en

    def save(self, *args, **kwargs):
        self.translate_fields({
            "route_no_en":"route_no_ne",
            "route_area_en": "route_area_ne",
            "pickup_point_en": "pickup_point_ne",
            "pickup_time_en": "pickup_time_ne",
            "return_time_en": "return_time_ne",
            "bus_no_en": "bus_no_ne",
        })
        super().save(*args, **kwargs)
        
class GalleryYear(models.Model, TranslateMixin):
    year_en = models.CharField(max_length=10, unique=True)  # Example: 2024
    year_ne = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.year_en

    def save(self, *args, **kwargs):
        self.translate_fields({
            "year_en": "year_ne",
        })
        super().save(*args, **kwargs)


class Gallery(models.Model, TranslateMixin):
    gallery_year = models.ForeignKey(
        GalleryYear,
        on_delete=models.CASCADE,
        related_name="galleries"
    )

    title_en = models.CharField("Title (EN)", max_length=200)
    title_ne = models.CharField("Title (NE)", max_length=200, blank=True)

    image = models.ImageField(upload_to="gallery/")
    is_event = models.BooleanField(default=False)
    # 🔗 New link field
    link = models.URLField(blank=True, null=True, help_text="Optional link (e.g. event details)")

    uploaded_at = models.DateTimeField(auto_now_add=True)

   

    def __str__(self):
        return f"{self.title_en} - {self.gallery_year.year_en}"

    def save(self, *args, **kwargs):
        self.translate_fields({
            "title_en": "title_ne",
        })
        super().save(*args, **kwargs)  
    
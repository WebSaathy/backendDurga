# from django.db import models

# # Create your models here.
# class SchoolPublication(models.Model):
#     Title = models.CharField(max_length=250)
#     Details =models.TextField()
#     date = models.DateField(auto_now=True)
#     pdf_file = models.FileField(upload_to="SchoolPublications/pdfs/")
    
    
# class TeacherPublication(models.Model):
#     Title = models.CharField(max_length=250)
#     Author =models.CharField(max_length=50)
#     Details =models.TextField()
#     date = models.DateField(auto_now=True)
#     pdf_file = models.FileField(upload_to="TeacherPublications/pdfs/")
    
# class StudentPublication(models.Model):
#     Title = models.CharField(max_length=250)
#     Author =models.CharField(max_length=50)
#     Details =models.TextField()
#     date = models.DateField(auto_now=True)
#     pdf_file = models.FileField(upload_to="StudentPublications/pdfs/")
    
    
from django.db import models
from googletrans import Translator
import nepali_datetime  # pip install nepali-datetime

# --------------------------
# Publications with auto Nepali date
# --------------------------

class SchoolPublication(models.Model):
    title_en = models.CharField(max_length=250)
    title_ne = models.CharField(max_length=250, blank=True, default="")
    details_en = models.TextField()
    details_ne = models.TextField(blank=True, default="")
    image = models.ImageField(upload_to='SchoolPublication/')
    date_en = models.DateField(auto_now=True)
    date_ne = models.CharField(max_length=50, blank=True)  # Nepali date as string
    
    pdf_file = models.FileField(upload_to="SchoolPublications/pdfs/")

    def save(self, *args, **kwargs):
        translator = Translator()
        try:
            if self.title_en and not self.title_ne:
                self.title_ne = translator.translate(self.title_en, src='en', dest='ne').text
            if self.details_en and not self.details_ne:
                self.details_ne = translator.translate(self.details_en, src='en', dest='ne').text
        except Exception as e:
            print("Translation Error (SchoolPublication):", e)

        # Set Nepali date automatically
        self.date_ne = nepali_datetime.date.today().strftime("%K-%M-%D")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title_en


class TeacherPublication(models.Model):
    title_en = models.CharField(max_length=250)
    title_ne = models.CharField(max_length=250, blank=True, default="")
    
    author_en = models.CharField(max_length=50)
    author_ne = models.CharField(max_length=50, blank=True, default="")
    details_en = models.TextField()
    details_ne = models.TextField(blank=True, default="")
    
    date_en = models.DateField(auto_now=True)
    date_ne = models.CharField(max_length=50, blank=True)
    image = models.ImageField(upload_to='TeacherPublication/')
    pdf_file = models.FileField(upload_to="TeacherPublications/pdfs/")

    def save(self, *args, **kwargs):
        translator = Translator()
        try:
            if self.title_en and not self.title_ne:
                self.title_ne = translator.translate(self.title_en, src='en', dest='ne').text
            if self.author_en and not self.author_ne:
                self.author_ne = translator.translate(self.author_en, src='en', dest='ne').text
            if self.details_en and not self.details_ne:
                self.details_ne = translator.translate(self.details_en, src='en', dest='ne').text
        except Exception as e:
            print("Translation Error (TeacherPublication):", e)

        # Set Nepali date automatically
        self.date_ne = nepali_datetime.date.today().strftime("%K-%M-%D")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title_en


class StudentPublication(models.Model):
    title_en = models.CharField(max_length=250)
    title_ne = models.CharField(max_length=250, blank=True, default="")
    author_en = models.CharField(max_length=50)
    author_ne = models.CharField(max_length=50, blank=True, default="")
    details_en = models.TextField()
    details_ne = models.TextField(blank=True, default="")
    
    date_en = models.DateField(auto_now=True)
    date_ne = models.CharField(max_length=50, blank=True)
    image = models.ImageField(upload_to='StudentPublication/')
    pdf_file = models.FileField(upload_to="StudentPublications/pdfs/")

    def save(self, *args, **kwargs):
        translator = Translator()
        try:
            if self.title_en and not self.title_ne:
                self.title_ne = translator.translate(self.title_en, src='en', dest='ne').text
            if self.author_en and not self.author_ne:
                self.author_ne = translator.translate(self.author_en, src='en', dest='ne').text
            if self.details_en and not self.details_ne:
                self.details_ne = translator.translate(self.details_en, src='en', dest='ne').text
        except Exception as e:
            print("Translation Error (StudentPublication):", e)

        # Set Nepali date automatically
        self.date_ne = nepali_datetime.date.today().strftime("%K-%M-%D")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title_en
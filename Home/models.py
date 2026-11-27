from django.db import models
from googletrans import Translator
from django.core.exceptions import ValidationError
# Create your models here.
class HeroImage(models.Model):
    title_en = models.CharField(max_length=100)
    title_ne = models.CharField(max_length=100, blank=True)
    image = models.ImageField(upload_to='Home/')

    def save(self, *args, **kwargs):
        # ---- Limit to 5 images ----
        if not self.pk and HeroImage.objects.count() >= 5:
            raise ValidationError("You can only upload a maximum of 5 images.")

        # ---- Translation logic ----
        translator = Translator()
        try:
            if self.title_en and not self.title_ne:
                self.title_ne = translator.translate(
                    self.title_en, src='en', dest='ne'
                ).text
        except Exception as e:
            print("Translation Error:", e)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title_en 


class HeroNotices(models.Model):
    title_en = models.CharField(max_length=100)
    title_ne = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        translator = Translator()
        try:
            if self.title_en and not self.title_ne:
                self.title_ne = translator.translate(
                    self.title_en, src='en', dest='ne'
                ).text
         
        except Exception as e:
            print("Translation Error:", e)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title_en
class Notices(models.Model):
    Title_en = models.CharField(max_length=100)
    Title_ne = models.CharField(max_length=100)
    
    def save(self, *args, **kwargs):
        translator = Translator()
        try:
            if self.title_en and not self.title_ne:
                self.title_ne = translator.translate(self.title_en, src='en', dest='ne').text
            
        except Exception as e:
            print("Translation Error :", e)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.Title_en


class HighAchiever(models.Model):
    name_en = models.CharField(max_length=255)
    name_ne = models.CharField(max_length=255, blank=True)

    title_en = models.CharField(max_length=255)
    title_ne = models.CharField(max_length=255, blank=True)

    gpa = models.DecimalField(max_digits=4, decimal_places=2)
    image = models.ImageField(upload_to="high_achievers/")

    def save(self, *args, **kwargs):
        translator = Translator()

        try:
            if self.name_en and not self.name_ne:
                self.name_ne = translator.translate(self.name_en, src='en', dest='ne').text

            if self.title_en and not self.title_ne:
                self.title_ne = translator.translate(self.title_en, src='en', dest='ne').text
        except Exception as e:
            print("Translation Error (HighAchiever):", e)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name_en
    
class PopUpNotice(models.Model):
    title_en = models.CharField(max_length=255)
    title_ne = models.CharField(max_length=255, blank=True)
    image = models.ImageField(upload_to="popup_notices/", blank=True, null=True)
    link = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        translator = Translator()
        try:
            if self.title_en and not self.title_ne:
                self.title_ne = translator.translate(self.title_en, src='en', dest='ne').text
        except Exception as e:
            print("Translation Error (PopUpNotice):", e)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title_en
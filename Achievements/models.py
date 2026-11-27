# from django.db import models

# # Create your models here.
# class years(models.Model):
#     year = models.CharField(max_length=10)

#     def __str__(self):
#         return self.year


# class Class(models.Model):
#     class_name = models.CharField(max_length=20)

#     def __str__(self):
#         return self.class_name
# class Achievements(models.Model):
#     years = models.ForeignKey(years, on_delete=models.CASCADE)
#     Class = models.ForeignKey(Class, on_delete=models.CASCADE)
#     name = models.CharField(max_length=100)
#     description = models.TextField()
#     GPA = models.FloatField()
    
# class TrophiesCollection(models.Model):
#     title = models.CharField(max_length=150)
#     image = models.ImageField(upload_to='TrophiesCollection/')
#     def __str__(self):
#         return self.title
    
# class StudentSays(models.Model):
#     name = models.CharField(max_length=60)
#     faculty = models.CharField(max_length=90)
#     message = models.TextField()
    

    
    
from django.db import models
from googletrans import Translator
import nepali_datetime  # pip install nepali-datetime

# --------------------------
# Year and Class
# --------------------------
class Years(models.Model):
    year_en = models.CharField(max_length=10)
    year_ne = models.CharField(max_length=10, blank=True, default="")

    def save(self, *args, **kwargs):
        translator = Translator()
        try:
            if self.year_en and not self.year_ne:
                self.year_ne = translator.translate(self.year_en, src='en', dest='ne').text
        except Exception as e:
            print("Translation Error (Years):", e)
        super().save(*args, **kwargs)
        class Meta:
         
         verbose_name = "Topper Year"
         verbose_name_plural = "Toppers Years"

    def __str__(self):
        return self.year_en


class Class(models.Model):
    class_name_en = models.CharField(max_length=20)
    class_name_ne = models.CharField(max_length=20, blank=True, default="")

    def save(self, *args, **kwargs):
        translator = Translator()
        try:
            if self.class_name_en and not self.class_name_ne:
                self.class_name_ne = translator.translate(self.class_name_en, src='en', dest='ne').text
        except Exception as e:
            print("Translation Error (Class):", e)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.class_name_en


# --------------------------
# Achievements
# --------------------------
class Achievements(models.Model):
    years = models.ForeignKey(Years, on_delete=models.CASCADE)
    Class = models.ForeignKey(Class, on_delete=models.CASCADE)

    name_en = models.CharField(max_length=100)
    name_ne = models.CharField(max_length=100, blank=True, default="")

    description_en = models.TextField()
    description_ne = models.TextField(blank=True, default="")

    GPA_en = models.FloatField()
    GPA_ne = models.CharField(max_length=20, blank=True)  # store GPA in Nepali digits if needed
    image = models.ImageField(upload_to="Achievements")
    def save(self, *args, **kwargs):
        translator = Translator()
        try:
            if self.name_en and not self.name_ne:
                self.name_ne = translator.translate(self.name_en, src='en', dest='ne').text
            if self.description_en and not self.description_ne:
                self.description_ne = translator.translate(self.description_en, src='en', dest='ne').text
            if self.GPA_en and not self.GPA_ne:
                # Convert float to Nepali numerals
                nepali_numbers = "०१२३४५६७८९"
                self.GPA_ne = "".join(nepali_numbers[int(d)] if d.isdigit() else d for d in str(self.GPA_en))
        except Exception as e:
            print("Translation Error (Achievements):", e)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name_en


# --------------------------
# Trophies Collection
# --------------------------
class TrophiesCollection(models.Model):
    title_en = models.CharField(max_length=150)
    title_ne = models.CharField(max_length=150, blank=True, default="")
    image = models.ImageField(upload_to='TrophiesCollection/')

    def save(self, *args, **kwargs):
        translator = Translator()
        try:
            if self.title_en and not self.title_ne:
                self.title_ne = translator.translate(self.title_en, src='en', dest='ne').text
        except Exception as e:
            print("Translation Error (TrophiesCollection):", e)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title_en


# --------------------------
# Student Says
# --------------------------
class StudentSays(models.Model):
    name_en = models.CharField(max_length=60)
    name_ne = models.CharField(max_length=60, blank=True, default="")

    faculty_en = models.CharField(max_length=90)
    faculty_ne = models.CharField(max_length=90, blank=True, default="")

    message_en = models.TextField()
    message_ne = models.TextField(blank=True, default="")

    date_en = models.DateField(auto_now=True)
    date_ne = models.CharField(max_length=50, blank=True)

    def save(self, *args, **kwargs):
        translator = Translator()
        try:
            if self.name_en and not self.name_ne:
                self.name_ne = translator.translate(self.name_en, src='en', dest='ne').text
            if self.faculty_en and not self.faculty_ne:
                self.faculty_ne = translator.translate(self.faculty_en, src='en', dest='ne').text
            if self.message_en and not self.message_ne:
                self.message_ne = translator.translate(self.message_en, src='en', dest='ne').text
        except Exception as e:
            print("Translation Error (StudentSays):", e)

        # Set Nepali date automatically
        self.date_ne = nepali_datetime.date.today().strftime("%K-%M-%D")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name_en
from django.db import models
from .utils.translation import translate_en_to_ne
# Create your models here.
# class Introduction(models.Model):
#     title_en = models.CharField(max_length=50)
#     title_ne = models.CharField(max_length=50, blank=True)

#     description_en = models.TextField()
#     description_ne = models.TextField(blank=True)

#     image = models.ImageField(upload_to='About/Introduction/')
#     def save(self, *args, **kwargs):
#         translator = Translator()
#         try:
#             if self.title_en and not self.title_ne:
#                 self.title_ne = translator.translate(self.title_en, src='en', dest='ne').text
#             if self.description_en and not self.description_ne:
#                 self.description_ne = translator.translate(self.description_en, src='en', dest='ne').text
#         except Exception as e:
#             print("Translation Error (Introduction):", e)
#         super().save(*args, **kwargs)

#     def __str__(self):
#         return f"Introduction: {self.title_en}"

    
# class PrincipleMessage(models.Model):
#     title_en = models.CharField(max_length=50)
#     title_ne = models.CharField(max_length=50, blank=True)

#     description_en = models.TextField()
#     description_ne = models.TextField(blank=True)
#     image = models.ImageField(upload_to='About/Principle')
#     def save(self, *args, **kwargs):
#         translator = Translator()
#         try:
#             if self.title_en and not self.title_ne:
#                 self.title_ne = translator.translate(self.title_en, src='en', dest='ne').text
#             if self.description_en and not self.description_ne:
#                 self.description_ne = translator.translate(self.description_en, src='en', dest='ne').text
#         except Exception as e:
#             print("Translation Error (Principle):", e)
#         super().save(*args, **kwargs)

#     def __str__(self):
#         return f"PrincipleMessage: {self.title_en}"

    
    
# class ChairPersonMessage(models.Model):
#     title_en = models.CharField(max_length=50)
#     title_ne = models.CharField(max_length=50, blank=True)

#     description_en = models.TextField()
#     description_ne = models.TextField()
#     image = models.ImageField(upload_to='About/Principle')
#     def save(self, *args, **kwargs):
#         translator = Translator()
#         try:
#             if self.title_en and not self.title_ne:
#                 self.title_ne = translator.translate(self.title_en, src='en', dest='ne').text
#             if self.description_en and not self.description_ne:
#                 self.description_ne = translator.translate(self.description_en, src='en', dest='ne').text
#         except Exception as e:
#             print("Translation Error (Principle):", e)
#         super().save(*args, **kwargs)

#     def __str__(self):
#         return f"ChairPersonMessage: {self.title_en}"
# translator = Translator()
# class Principal(models.Model):
#     name_en = models.CharField(max_length=100)
#     name_ne = models.CharField(max_length=100, blank=True)

#     position_en = models.CharField(max_length=100)
#     position_ne = models.CharField(max_length=100, blank=True)

#     faculty_en = models.CharField(max_length=100, blank=True)
#     faculty_ne = models.CharField(max_length=100, blank=True)

#     image = models.ImageField(upload_to="About/Principal")

#     def save(self, *args, **kwargs):
#         try:
#             if self.name_en and not self.name_ne:
#                 self.name_ne = translator.translate(self.name_en, src='en', dest='ne').text

#             if self.position_en and not self.position_ne:
#                 self.position_ne = translator.translate(self.position_en, src='en', dest='ne').text

#             if self.faculty_en and not self.faculty_ne:
#                 self.faculty_ne = translator.translate(self.faculty_en, src='en', dest='ne').text

#         except Exception as e:
#             print("Translation Error (Principal):", e)

#         super().save(*args, **kwargs)

#     def __str__(self):
#         return f"Principal: {self.name_en}"


# class VicePrincipal(models.Model):
#     name_en = models.CharField(max_length=100)
#     name_ne = models.CharField(max_length=100, blank=True)

#     position_en = models.CharField(max_length=100)
#     position_ne = models.CharField(max_length=100, blank=True)

#     faculty_en = models.CharField(max_length=100, blank=True)
#     faculty_ne = models.CharField(max_length=100, blank=True)

#     image = models.ImageField(upload_to="About/VicePrincipal")

#     def save(self, *args, **kwargs):
#         try:
#             if self.name_en and not self.name_ne:
#                 self.name_ne = translator.translate(self.name_en, src='en', dest='ne').text

#             if self.position_en and not self.position_ne:
#                 self.position_ne = translator.translate(self.position_en, src='en', dest='ne').text

#             if self.faculty_en and not self.faculty_ne:
#                 self.faculty_ne = translator.translate(self.faculty_en, src='en', dest='ne').text

#         except Exception as e:
#             print("Translation Error (Vice Principal):", e)

#         super().save(*args, **kwargs)

#     def __str__(self):
#         return f"Vice Principal: {self.name_en}"
    

# class HistoryYear(models.Model):
#     Year_en = models.CharField(max_length=50)
#     Year_ne = models.CharField(max_length=50, blank=True)
    
#     def save(self, *args, **kwargs):
#         translator = Translator()
#         try:
#             if self.Year_en and not self.Year_ne:
#                 self.Year_ne = translator.translate(self.Year_en, src='en', dest='ne').text
#         except Exception as e:
#             print("Translation Error (HistoryYear):", e)
#         super().save(*args, **kwargs)
        
#     def __str__(self):
#         return self.Year_en
    
# class HistoryEvent(models.Model):
#     year = models.ForeignKey(HistoryYear, on_delete=models.CASCADE, related_name='events')
#     title_en = models.CharField(max_length=250)
#     title_ne = models.CharField(max_length=250, blank=True)

class Introduction(models.Model):
    title_en = models.CharField(max_length=50)
    title_ne = models.CharField(max_length=50, blank=True)

    description_en = models.TextField()
    description_ne = models.TextField(blank=True)

    image = models.ImageField(upload_to='About/Introduction/')

    def save(self, *args, **kwargs):
        if self.title_en and not self.title_ne:
            self.title_ne = translate_en_to_ne(self.title_en)

        if self.description_en and not self.description_ne:
            self.description_ne = translate_en_to_ne(self.description_en)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title_en
    
# class PrincipleMessage(models.Model):
#     title_en = models.CharField(max_length=50)
#     title_ne = models.CharField(max_length=50, blank=True)

#     description_en = models.TextField()
#     description_ne = models.TextField(blank=True)

#     image = models.ImageField(upload_to='About/Principle')

#     def save(self, *args, **kwargs):
#         if self.title_en and not self.title_ne:
#             self.title_ne = translate_en_to_ne(self.title_en)

#         if self.description_en and not self.description_ne:
#             self.description_ne = translate_en_to_ne(self.description_en)

#         super().save(*args, **kwargs)

#     def __str__(self):
#         return self.title_en
    
# class ChairPersonMessage(models.Model):
#     title_en = models.CharField(max_length=50)
#     title_ne = models.CharField(max_length=50, blank=True)

#     description_en = models.TextField()
#     description_ne = models.TextField(blank=True)

#     image = models.ImageField(upload_to='About/ChairPerson')

#     def save(self, *args, **kwargs):
#         if self.title_en and not self.title_ne:
#             self.title_ne = translate_en_to_ne(self.title_en)

#         if self.description_en and not self.description_ne:
#             self.description_ne = translate_en_to_ne(self.description_en)

#         super().save(*args, **kwargs)

#     def __str__(self):
#         return self.title_en
    
class Principal(models.Model):
    name_en = models.CharField(max_length=100)
    name_ne = models.CharField(max_length=100, blank=True)

    position_en = models.CharField(max_length=100)
    position_ne = models.CharField(max_length=100, blank=True)

    faculty_en = models.CharField(max_length=100, blank=True)
    faculty_ne = models.CharField(max_length=100, blank=True)

    image = models.ImageField(upload_to="About/Principal")

    def save(self, *args, **kwargs):
        if self.name_en and not self.name_ne:
            self.name_ne = translate_en_to_ne(self.name_en)

        if self.position_en and not self.position_ne:
            self.position_ne = translate_en_to_ne(self.position_en)

        if self.faculty_en and not self.faculty_ne:
            self.faculty_ne = translate_en_to_ne(self.faculty_en)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name_en
    
class VicePrincipal(models.Model):
    name_en = models.CharField(max_length=100)
    name_ne = models.CharField(max_length=100, blank=True)

    position_en = models.CharField(max_length=100)
    position_ne = models.CharField(max_length=100, blank=True)

    faculty_en = models.CharField(max_length=100, blank=True)
    faculty_ne = models.CharField(max_length=100, blank=True)

    image = models.ImageField(upload_to="About/VicePrincipal")

    def save(self, *args, **kwargs):
        if self.name_en and not self.name_ne:
            self.name_ne = translate_en_to_ne(self.name_en)

        if self.position_en and not self.position_ne:
            self.position_ne = translate_en_to_ne(self.position_en)

        if self.faculty_en and not self.faculty_ne:
            self.faculty_ne = translate_en_to_ne(self.faculty_en)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name_en
class HistoryYear(models.Model):
    Year_en = models.CharField(max_length=50)
    Year_ne = models.CharField(max_length=50, blank=True)

    def save(self, *args, **kwargs):
        if self.Year_en and not self.Year_ne:
            self.Year_ne = translate_en_to_ne(self.Year_en)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.Year_en
    
class HistoryEvent(models.Model):
    year = models.ForeignKey(
        HistoryYear,
        on_delete=models.CASCADE,
        related_name='events'
    )

    title_en = models.CharField(max_length=250)
    title_ne = models.CharField(max_length=250, blank=True)

    def save(self, *args, **kwargs):
        if self.title_en and not self.title_ne:
            self.title_ne = translate_en_to_ne(self.title_en)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title_en
    
    
class Faculty(models.Model):
    name_en = models.CharField(max_length=200)
    name_ne = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)
    def save(self, *args, **kwargs):
        if self.name_en and not self.name_ne:
            self.name_ne = translate_en_to_ne(self.name_en)

        super().save(*args, **kwargs)

    class Meta:
        ordering = ['order']
        verbose_name = "Faculty"
        verbose_name_plural = "Faculties"

    def __str__(self):
        return self.name_en


class Team(models.Model):
    faculty = models.ForeignKey(
        Faculty,
        on_delete=models.CASCADE,
        related_name="teachers"
    )

    name_en = models.CharField(max_length=200)
    name_ne = models.CharField(max_length=200, blank=True)

    position_en = models.CharField(max_length=200)
    position_ne = models.CharField(max_length=200, blank=True)

    image = models.ImageField(upload_to="team/")
    order = models.PositiveIntegerField(default=0)
    links = models.URLField(blank=True, null=True)

    def save(self, *args, **kwargs):
        if self.name_en and not self.name_ne:
            self.name_ne = translate_en_to_ne(self.name_en)

        if self.position_en and not self.position_ne:
            self.position_ne = translate_en_to_ne(self.position_en)

        super().save(*args, **kwargs)

    class Meta:
        verbose_name = "Team Member"
        verbose_name_plural = "Team Members"

    def __str__(self):
        return self.name_en
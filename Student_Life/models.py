# from django.db import models
# from googletrans import Translator

# # Create your models here.
# # 
    

# class Activities(models.Model):
#     title_en = models.CharField(max_length=50)
#     title_ne = models.CharField(max_length=50, blank=True)

#     description_en = models.CharField(max_length=100)
#     description_ne = models.CharField(max_length=100, blank=True)

#     image = models.ImageField(upload_to='activities/')

#     def save(self, *args, **kwargs):
#         translator = Translator()

#         try:
#             # Translate title
#             if self.title_en and not self.title_ne:
#                 self.title_ne = translator.translate(
#                     self.title_en,
#                     src='en',
#                     dest='ne'
#                 ).text

#             # Translate description
#             if self.description_en and not self.description_ne:
#                 self.description_ne = translator.translate(
#                     self.description_en,
#                     src='en',
#                     dest='ne'
#                 ).text

#         except Exception as e:
#             print("Translation Error:", e)

#         super().save(*args, **kwargs)

#     def __str__(self):
#         return self.title_en
# class UniformedAndServiceBaseActivities(models.Model):
#     title = models.CharField(max_length=50)
#     description = models.CharField(max_length=150)
#     image = models.ImageField(upload_to='uniformed_and_service_base_activities/')
#     def __str__(self):
#         return self.title
    
    
# class SportsAchievements(models.Model):
#     title = models.CharField(max_length=60)
#     description = models.CharField(max_length=150)
#     image = models.ImageField(upload_to='sports/')
#     def __str__(self):
#         return self.title
    
# class SchoolCaptain(models.Model):
#     name = models.CharField(max_length=30)
#     position = models.CharField(max_length=30)
#     image = models.ImageField(upload_to='school_captains/')
#     def __str__(self):
#         return self.name
    
# class  ClubsAndHouseCaptain(models.Model):
#     Clubs_And_House_Name = models.CharField(max_length=30)
#     captain_name = models.CharField(max_length=30)
#     position = models.CharField(max_length=30)
#     image = models.ImageField(upload_to='house_captains/')
#     def __str__(self):
#         return f"House Name: {self.Clubs_And_House_Name} - Captain: {self.captain_name}"
    
# class facility(models.Model):
#     title = models.CharField(max_length=50)
#     description = models.CharField(max_length=150)
#     image = models.ImageField(upload_to='facilities/')
#     def __str__(self):
#         return f"Facility: {self.title}"

# class CommunityProgram(models.Model):
#     title = models.CharField(max_length=50)
#     description = models.CharField(max_length=150)
#     image = models.ImageField(upload_to='community_services/')
#     def __str__(self):
#         return f"Community Programs: {self.title}"
    


# models.py
from django.db import models
from googletrans import Translator

# Activities (you already have this; included for completeness)
class Activities(models.Model):
    title_en = models.CharField(max_length=50)
    title_ne = models.CharField(max_length=50, blank=True)

    description_en = models.CharField(max_length=100)
    description_ne = models.CharField(max_length=100, blank=True)

    image = models.ImageField(upload_to='activities/')

    def save(self, *args, **kwargs):
        translator = Translator()
        try:
            if self.title_en and not self.title_ne:
                self.title_ne = translator.translate(self.title_en, src='en', dest='ne').text
            if self.description_en and not self.description_ne:
                self.description_ne = translator.translate(self.description_en, src='en', dest='ne').text
        except Exception as e:
            print("Translation Error (Activities):", e)
        super().save(*args, **kwargs)

    def __str__(self):
        
        return self.title_en

# Uniformed and Service Base Activities
class UniformedAndServiceBaseActivities(models.Model):
    title_en = models.CharField(max_length=50)
    title_ne = models.CharField(max_length=50, blank=True)

    description_en = models.CharField(max_length=150)
    description_ne = models.CharField(max_length=150, blank=True)

    image = models.ImageField(upload_to='uniformed_and_service_base_activities/')

    def save(self, *args, **kwargs):
        translator = Translator()
        try:
            if self.title_en and not self.title_ne:
                self.title_ne = translator.translate(self.title_en, src='en', dest='ne').text
            if self.description_en and not self.description_ne:
                self.description_ne = translator.translate(self.description_en, src='en', dest='ne').text
        except Exception as e:
            print("Translation Error (UniformedAndServiceBaseActivities):", e)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title_en

# Sports Achievements
class SportsAchievements(models.Model):
    title_en = models.CharField(max_length=60)
    title_ne = models.CharField(max_length=60, blank=True)

    description_en = models.CharField(max_length=150)
    description_ne = models.CharField(max_length=150, blank=True)

    image = models.ImageField(upload_to='sports/')

    def save(self, *args, **kwargs):
        translator = Translator()
        try:
            if self.title_en and not self.title_ne:
                self.title_ne = translator.translate(self.title_en, src='en', dest='ne').text
            if self.description_en and not self.description_ne:
                self.description_ne = translator.translate(self.description_en, src='en', dest='ne').text
        except Exception as e:
            print("Translation Error (SportsAchievements):", e)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title_en

# School Captain (name left untranslated; position translatable)
class SchoolCaptain(models.Model):
    name_en = models.CharField(max_length=30) 
    name_ne = models.CharField(max_length=60,blank=True) 
    
    position_en = models.CharField(max_length=30)
    position_ne = models.CharField(max_length=60, blank=True)
    image = models.ImageField(upload_to='school_captains/')

    def save(self, *args, **kwargs):
        translator = Translator()
        try:
            if self.name_en and not self.name_ne:
                self.name_ne = translator.translate(self.name_en,src='en',dest='ne').text
            if self.position_en and not self.position_ne:
                self.position_ne = translator.translate(self.position_en, src='en', dest='ne').text
        except Exception as e:
            print("Translation Error (SchoolCaptain):", e)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name_en

# Clubs and House Captain
class ClubsAndHouseCaptain(models.Model):
    clubs_and_house_name_en = models.CharField(max_length=30)
    clubs_and_house_name_ne = models.CharField(max_length=30, blank=True)

    captain_name_en = models.CharField(max_length=30) 
    captain_name_ne = models.CharField(max_length=60,blank=True)
    position_en = models.CharField(max_length=30)
    position_ne = models.CharField(max_length=30, blank=True)

    image = models.ImageField(upload_to='house_captains/')

    def save(self, *args, **kwargs):
        translator = Translator()
        try:
            if self.captain_name_en and not self.captain_name_ne:
                self.captain_name_ne = translator.translate(self.captain_name_en,src='en',dest='ne').text
            if self.clubs_and_house_name_en and not self.clubs_and_house_name_ne:
                self.clubs_and_house_name_ne = translator.translate(self.clubs_and_house_name_en, src='en', dest='ne').text
            if self.position_en and not self.position_ne:
                self.position_ne = translator.translate(self.position_en, src='en', dest='ne').text
        except Exception as e:
            print("Translation Error (ClubsAndHouseCaptain):", e)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"House Name: {self.clubs_and_house_name_en} - Captain: {self.captain_name_en}"

# Facility (capitalized)
class Facility(models.Model):
    title_en = models.CharField(max_length=50)
    title_ne = models.CharField(max_length=50, blank=True)

    description_en = models.CharField(max_length=150)
    description_ne = models.CharField(max_length=150, blank=True)

    image = models.ImageField(upload_to='facilities/')

    def save(self, *args, **kwargs):
        translator = Translator()
        try:
            if self.title_en and not self.title_ne:
                self.title_ne = translator.translate(self.title_en, src='en', dest='ne').text
            if self.description_en and not self.description_ne:
                self.description_ne = translator.translate(self.description_en, src='en', dest='ne').text
        except Exception as e:
            print("Translation Error (Facility):", e)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Facility: {self.title_en}"


class FeatureFacility(models.Model):
    title_en = models.CharField(max_length=30)
    title_ne = models.CharField(max_length=30, blank=True)
    image = models.ImageField(upload_to="feature_facilities/")
    
    def save(self, *args, **kwargs):
        translator = Translator()
        try:
            if self.title_en and not self.title_ne:
                self.title_ne = translator.translate(self.title_en, src='en', dest='ne').text
        except Exception as e:
            print("Translation Error (FeatureFacility):", e)
        super().save(*args, **kwargs)
    def __str__(self):
        return self.title_en


class FeatureFacilityDescription(models.Model):
    feature_facility = models.ForeignKey(
        FeatureFacility,
        on_delete=models.CASCADE,
        related_name="descriptions"
    )
    description_en = models.CharField(max_length=250)
    description_ne = models.CharField(max_length=250, blank=True)

    def save(self, *args, **kwargs):
        translator = Translator()
        try:
            if self.description_en and not self.description_ne:
                self.description_ne = translator.translate(self.description_en, src='en', dest='ne').text
        except Exception as e:
            print("Translation Error (FeatureFacilityDescription):", e)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.feature_facility.title_en} - {self.description_en[:30]}..."
# Community Program
class CommunityProgram(models.Model):
    title_en = models.CharField(max_length=50)
    title_ne = models.CharField(max_length=50, blank=True)

    description_en = models.CharField(max_length=150)
    description_ne = models.CharField(max_length=150, blank=True)

    image = models.ImageField(upload_to='community_services/')

    def save(self, *args, **kwargs):
        translator = Translator()
        try:
            if self.title_en and not self.title_ne:
                self.title_ne = translator.translate(self.title_en, src='en', dest='ne').text
            if self.description_en and not self.description_ne:
                self.description_ne = translator.translate(self.description_en, src='en', dest='ne').text
        except Exception as e:
            print("Translation Error (CommunityProgram):", e)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Community Programs: {self.title_en}"
from rest_framework import serializers
from .models import Activities, FeatureFacility, FeatureFacilityDescription, UniformedAndServiceBaseActivities, SportsAchievements, SchoolCaptain, ClubsAndHouseCaptain, Facility, CommunityProgram  

# class ActivitiesSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Activities
#         fields = ['id', 'title', 'description', 'image']
        
class ActivitiesSerializer(serializers.ModelSerializer):
    # title = serializers.SerializerMethodField()
    # description = serializers.SerializerMethodField()

    class Meta:
        model = Activities
        # fields = ["id", "title", "description", "image"]
        fields = '__all__'


    # def get_title(self, obj):
    #     lang = self.context.get("lang", "en")

    #     if lang == "ne" and obj.title_ne:
    #         return obj.title_ne

    #     return obj.title_en

    # def get_description(self, obj):
    #     lang = self.context.get("lang", "en")

    #     if lang == "ne" and obj.description_ne:
    #         return obj.description_ne

    #     return obj.description_en
class UniformedAndServiceBaseActivitiesSerializer(serializers.ModelSerializer):
    class Meta:
        model = UniformedAndServiceBaseActivities
        # fields = ['id', 'title', 'description', 'image']
        fields = '__all__'
        
class SportsAchievementsSerializer(serializers.ModelSerializer):
    class Meta:
        model = SportsAchievements
        fields = '__all__'
        
class SchoolCaptainSerializer(serializers.ModelSerializer):
    class Meta:
        model = SchoolCaptain
        fields = '__all__'
        # fields = ['id', 'name', 'position', 'image']
class ClubsAndHouseCaptainSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClubsAndHouseCaptain
        fields = '__all__'
        # fields = ['id', 'Clubs_And_House_Name', 'captain_name', 'position', 'image']
class FacilitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Facility
        fields = '__all__'
        # fields = ['id', 'title', 'description', 'image']    

class FeatureFacilityDescriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeatureFacilityDescription
        fields = [
            "id",
            "description_en",
            "description_ne",
        ]


class FeatureFacilitySerializer(serializers.ModelSerializer):
    descriptions = FeatureFacilityDescriptionSerializer(many=True, read_only=True)

    class Meta:
        model = FeatureFacility
        fields = [
            "id",
            "title_en",
            "title_ne",
            "image",
            "descriptions",
        ]
class CommunityProgramSerializer(serializers.ModelSerializer):
    class Meta:
        model = CommunityProgram
        fields = '__all__'
        # fields = ['id', 'title', 'description', 'image']


# # serializers.py
# from rest_framework import serializers
# from .models import (
#     Activities,
#     UniformedAndServiceBaseActivities,
#     SportsAchievements,
#     SchoolCaptain,
#     ClubsAndHouseCaptain,
#     Facility,
#     CommunityProgram,
# )

# class ActivitiesSerializer(serializers.ModelSerializer):
#     title = serializers.SerializerMethodField()
#     description = serializers.SerializerMethodField()

#     class Meta:
#         model = Activities
#         fields = ["id", "title", "description", "image"]

#     def get_title(self, obj):
#         lang = self.context.get("lang", "en")
#         if lang.startswith("ne") and obj.title_ne:
#             return obj.title_ne
#         return obj.title_en

#     def get_description(self, obj):
#         lang = self.context.get("lang", "en")
#         if lang.startswith("ne") and obj.description_ne:
#             return obj.description_ne
#         return obj.description_en

# class UniformedAndServiceBaseActivitiesSerializer(serializers.ModelSerializer):
#     title = serializers.SerializerMethodField()
#     description = serializers.SerializerMethodField()

#     class Meta:
#         model = UniformedAndServiceBaseActivities
#         fields = ["id", "title", "description", "image"]

#     def get_title(self, obj):
#         lang = self.context.get("lang", "en")
#         return obj.title_ne if lang.startswith("ne") and obj.title_ne else obj.title_en

#     def get_description(self, obj):
#         lang = self.context.get("lang", "en")
#         return obj.description_ne if lang.startswith("ne") and obj.description_ne else obj.description_en

# class SportsAchievementsSerializer(serializers.ModelSerializer):
#     title = serializers.SerializerMethodField()
#     description = serializers.SerializerMethodField()

#     class Meta:
#         model = SportsAchievements
#         fields = ["id", "title", "description", "image"]

#     def get_title(self, obj):
#         lang = self.context.get("lang", "en")
#         return obj.title_ne if lang.startswith("ne") and obj.title_ne else obj.title_en

#     def get_description(self, obj):
#         lang = self.context.get("lang", "en")
#         return obj.description_ne if lang.startswith("ne") and obj.description_ne else obj.description_en

# class SchoolCaptainSerializer(serializers.ModelSerializer):
#     position = serializers.SerializerMethodField()

#     class Meta:
#         model = SchoolCaptain
#         fields = ["id", "name", "position", "image"]

#     def get_position(self, obj):
#         lang = self.context.get("lang", "en")
#         return obj.position_ne if lang.startswith("ne") and obj.position_ne else obj.position_en

# class ClubsAndHouseCaptainSerializer(serializers.ModelSerializer):
#     clubs_and_house_name = serializers.SerializerMethodField()
#     position = serializers.SerializerMethodField()

#     class Meta:
#         model = ClubsAndHouseCaptain
#         fields = ["id", "clubs_and_house_name", "captain_name", "position", "image"]

#     def get_clubs_and_house_name(self, obj):
#         lang = self.context.get("lang", "en")
#         return obj.clubs_and_house_name_ne if lang.startswith("ne") and obj.clubs_and_house_name_ne else obj.clubs_and_house_name_en

#     def get_position(self, obj):
#         lang = self.context.get("lang", "en")
#         return obj.position_ne if lang.startswith("ne") and obj.position_ne else obj.position_en

# class FacilitySerializer(serializers.ModelSerializer):
#     title = serializers.SerializerMethodField()
#     description = serializers.SerializerMethodField()

#     class Meta:
#         model = Facility
#         fields = ["id", "title", "description", "image"]

#     def get_title(self, obj):
#         lang = self.context.get("lang", "en")
#         return obj.title_ne if lang.startswith("ne") and obj.title_ne else obj.title_en

#     def get_description(self, obj):
#         lang = self.context.get("lang", "en")
#         return obj.description_ne if lang.startswith("ne") and obj.description_ne else obj.description_en

# class CommunityProgramSerializer(serializers.ModelSerializer):
#     title = serializers.SerializerMethodField()
#     description = serializers.SerializerMethodField()

#     class Meta:
#         model = CommunityProgram
#         fields = ["id", "title", "description", "image"]

#     def get_title(self, obj):
#         lang = self.context.get("lang", "en")
#         return obj.title_ne if lang.startswith("ne") and obj.title_ne else obj.title_en

#     def get_description(self, obj):
#         lang = self.context.get("lang", "en")
#         return obj.description_ne if lang.startswith("ne") and obj.description_ne else obj.description_en
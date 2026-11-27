from rest_framework import serializers

from .models import Years, Class, Achievements,TrophiesCollection,StudentSays
class YearsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Years
        fields = '__all__'
        
class ClassSerializer(serializers.ModelSerializer):
    class Meta:
        model = Class
        fields = '__all__'
class AchievementsSerializer(serializers.ModelSerializer):
    years = YearsSerializer(read_only=True)
    Class = ClassSerializer(read_only=True)
    
    class Meta:
        model = Achievements
        fields = '__all__'
        
class TrophiesSerializer(serializers.ModelSerializer):
    class Meta:
        model = TrophiesCollection
        fields = '__all__'
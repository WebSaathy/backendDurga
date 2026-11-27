from rest_framework import serializers
from .models import HeroImage,Notices,HeroNotices,HighAchiever,PopUpNotice



class PopUpNoticeSerializer(serializers.ModelSerializer):
    class Meta:
        model = PopUpNotice
        fields = "__all__"

    def validate(self, attrs):
        # Block creation if one record already exists
        if self.instance is None and PopUpNotice.objects.exists():
            raise serializers.ValidationError("Only one PopUpNotice is allowed.")
        return attrs
class HighAchieverSerializer(serializers.ModelSerializer):
    class Meta:
        model = HighAchiever
        fields = [
            "id",
            "name_en",
            "name_ne",
            "title_en",
            "title_ne",
            "gpa",
            "image",
        ]



class HeroImageSerializer(serializers.ModelSerializer):
   

    class Meta:
        model = HeroImage
      
        fields = '__all__'
        
        

class NoticesSerializer(serializers.ModelSerializer):
   

    class Meta:
        model = Notices
   
        fields = '__all__'

class HeroNoticesSerializer(serializers.ModelSerializer):
   

    class Meta:
        model = HeroNotices
   
        fields = '__all__'
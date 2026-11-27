from rest_framework import serializers
from .models import (
    Introduction,
    # PrincipleMessage,
    # ChairPersonMessage,
    Principal,
    VicePrincipal,
    HistoryYear,
    HistoryEvent,
    Faculty, Team
)


class IntroductionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Introduction
        fields = "__all__"


# class PrincipleMessageSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = PrincipleMessage
#         fields = "__all__"


# class ChairPersonMessageSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = ChairPersonMessage
#         fields = "__all__"


class PrincipalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Principal
        fields = "__all__"


class VicePrincipalSerializer(serializers.ModelSerializer):
    class Meta:
        model = VicePrincipal
        fields = "__all__"

class HistoryEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = HistoryEvent
        fields = ("title_en", "title_ne")
        
class HistoryGroupedSerializer(serializers.ModelSerializer):
    events = serializers.SerializerMethodField()

    class Meta:
        model = HistoryYear
        fields = ("Year_en", "Year_ne", "events")

    def get_events(self, obj):
        events = obj.events.all().order_by("id")
        return HistoryEventSerializer(events, many=True).data
    
    
class FacultySerializer(serializers.ModelSerializer):
    class Meta:
        model = Faculty
        fields = "__all__"


class TeamSerializer(serializers.ModelSerializer):
    faculty_name_en = serializers.CharField(source="faculty.name_en", read_only=True)
    faculty_name_ne = serializers.CharField(source="faculty.name_ne", read_only=True)

    class Meta:
        model = Team
        fields = [
            "id",
            "faculty",
            "faculty_name_en",
            "faculty_name_ne",
            "name_en",
            "name_ne",
            "position_en",
            "position_ne",
            "image",
            "order",
            "links",
        ]
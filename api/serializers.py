# from rest_framework import serializers
# from .models import NewsAndEvents, NewsAndEventsParagraph

# # Serializer for paragraph
# class ParagraphSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = NewsAndEventsParagraph
#         fields = ['paragraph']

# # Serializer for NewsAndEvents with nested paragraphs
# class NewsAndEventsSerializer(serializers.ModelSerializer):
#     paragraphs = ParagraphSerializer(many=True, read_only=True)

#     class Meta:
#         model = NewsAndEvents
#         fields = ['id', 'title', 'subTitle', 'Nepali_date', 'paragraphs']


from rest_framework import serializers
from .models import (
    GalleryYear,
    Notice,
    LatestUpdate,
    NewsAndEvents,
    NewsAndEventsParagraph,
    AcademicCalendar,
    BusRoute,
    Gallery
)


class NoticeSerializer(serializers.ModelSerializer):
    pdf_file = serializers.FileField(required=False, allow_null=True)

    class Meta:
        model = Notice
        fields = "__all__"
        read_only_fields = ("created_at",)


class LatestUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = LatestUpdate
        fields = "__all__"
        read_only_fields = ("created_at",)


class NewsAndEventsParagraphSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(required=False)

    class Meta:
        model = NewsAndEventsParagraph
        fields = ("id", "paragraph_en", "paragraph_ne", "order")


class NewsAndEventsSerializer(serializers.ModelSerializer):
    paragraphs = NewsAndEventsParagraphSerializer(many=True, required=False)

    class Meta:
        model = NewsAndEvents
        fields = ("id", "title_en", "title_ne", "subtitle_en", "subtitle_ne","Author_en","Author_ne","image",
                  "nepali_date_en", "nepali_date_ne", "created_at", "paragraphs")
        read_only_fields = ("created_at",)

    def create(self, validated_data):
        paragraphs_data = validated_data.pop("paragraphs", [])
        news = NewsAndEvents.objects.create(**validated_data)

        for p in paragraphs_data:
            NewsAndEventsParagraph.objects.create(news_event=news, **p)
        return news

    def update(self, instance, validated_data):
        paragraphs_data = validated_data.pop("paragraphs", None)

        # Update simple fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        if paragraphs_data is not None:
            # Simple approach: delete existing paragraphs and recreate.
            # (If you need to preserve IDs and partial updates, implement more complex logic.)
            instance.paragraphs.all().delete()
            for p in paragraphs_data:
                NewsAndEventsParagraph.objects.create(news_event=instance, **p)

        return instance


class AcademicCalendarSerializer(serializers.ModelSerializer):
    pdf_file = serializers.FileField(required=False, allow_null=True)

    class Meta:
        model = AcademicCalendar
        fields = "__all__"


class BusRouteSerializer(serializers.ModelSerializer):
    pdf_file = serializers.FileField(required=False, allow_null=True)

    class Meta:
        model = BusRoute
        fields = "__all__"
        
        
class GalleryYearsSerializer(serializers.ModelSerializer):
    class Meta:
        model = GalleryYear
        fields = ["id", "year_en", "year_ne"]


class GallerySerializer(serializers.ModelSerializer):
    gallery_year = GalleryYearsSerializer(read_only=True)
    gallery_year_id = serializers.PrimaryKeyRelatedField(
        queryset=GalleryYear.objects.all(),
        source="gallery_year",
        write_only=True
    )

    class Meta:
        model = Gallery 
        fields = [
            "id",
            "gallery_year",
            "gallery_year_id",
            "title_en",
            "title_ne",
            "image",
            "link",
            "is_event",
            "uploaded_at",
        ]

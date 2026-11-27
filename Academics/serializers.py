from rest_framework import serializers
from .models import LearningResources, Evaluation_And_Grading, AcademicPrograms, AcademicHead, AcademicPoint
from django.db import transaction

class LearningResourcesSerializer(serializers.ModelSerializer):
    class Meta:
        model = LearningResources
        fields = "__all__"


class EvaluationAndGradingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Evaluation_And_Grading
        fields = "__all__"
        
        
class AcademicPointSerializer(serializers.ModelSerializer):
    class Meta:
        model = AcademicPoint
        fields = ("id", "text_en", "text_ne", "order")
        read_only_fields = ("id",)


class AcademicHeadSerializer(serializers.ModelSerializer):
    points = AcademicPointSerializer(many=True, required=False)

    class Meta:
        model = AcademicHead
        # Note: 'academic' is not required here when used nested under Academic
        fields = ("id", "academic", "header_en", "header_ne", "order", "points")
        read_only_fields = ("id", "academic")

    def create(self, validated_data):
        points_data = validated_data.pop("points", [])
        # academic must be set by the caller (parent) — but keep create simple for standalone use:
        head = AcademicHead.objects.create(**validated_data)
        for p in points_data:
            AcademicPoint.objects.create(head=head, **p)
        return head

    def update(self, instance, validated_data):
        points_data = validated_data.pop("points", None)
        instance.header_en = validated_data.get("header_en", instance.header_en)
        instance.header_ne = validated_data.get("header_ne", instance.header_ne)
        instance.order = validated_data.get("order", instance.order)
        instance.save()

        if points_data is not None:
            # simple strategy: delete & recreate points
            instance.points.all().delete()
            for p in points_data:
                AcademicPoint.objects.create(head=instance, **p)

        return instance


class AcademicSerializer(serializers.ModelSerializer):
    heads = AcademicHeadSerializer(many=True, required=False)
    image = serializers.ImageField(required=False, allow_null=True)

    class Meta:
        model = AcademicPrograms
        fields = (
            "id",
            "title_en",
            "title_ne",
            "description_en",
            "description_ne",
            "image",
            "order",
            "heads",
        )
        read_only_fields = ("id",)

    @transaction.atomic
    def create(self, validated_data):
        heads_data = validated_data.pop("heads", [])
        academic = Academic.objects.create(**validated_data)
        for h in heads_data:
            points = h.pop("points", [])
            head = AcademicHead.objects.create(academic=academic, **h)
            for p in points:
                AcademicPoint.objects.create(head=head, **p)
        return academic

    @transaction.atomic
    def update(self, instance, validated_data):
        heads_data = validated_data.pop("heads", None)
        instance.title_en = validated_data.get("title_en", instance.title_en)
        instance.title_ne = validated_data.get("title_ne", instance.title_ne)
        instance.description_en = validated_data.get("description_en", instance.description_en)
        instance.description_ne = validated_data.get("description_ne", instance.description_ne)
        instance.order = validated_data.get("order", instance.order)

        if "image" in validated_data:
            instance.image = validated_data.get("image")

        instance.save()

        if heads_data is not None:
            # simple: wipe existing heads (and their points via FK cascade) and recreate
            instance.heads.all().delete()
            for h in heads_data:
                points = h.pop("points", [])
                head = AcademicHead.objects.create(academic=instance, **h)
                for p in points:
                    AcademicPoint.objects.create(head=head, **p)

        return instance
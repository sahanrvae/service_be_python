from rest_framework import serializers


class DependencyStatusSerializer(serializers.Serializer):
    configured = serializers.BooleanField()
    reachable = serializers.BooleanField(allow_null=True)
    detail = serializers.CharField(allow_blank=True)


class HealthStatusSerializer(serializers.Serializer):
    status = serializers.ChoiceField(choices=['ok', 'degraded'])
    service = serializers.CharField()
    environment = serializers.CharField()
    api_version = serializers.CharField()
    dependencies = serializers.DictField(child=serializers.JSONField())
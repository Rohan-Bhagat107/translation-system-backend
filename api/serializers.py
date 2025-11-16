from rest_framework import serializers
from .models import TranslationJob

class TranslationJobSerializer(serializers.ModelSerializer):
    class Meta:
        model = TranslationJob
        fields = '__all__'
        read_only_fields = ('status', 'translated_text', 'created_at')

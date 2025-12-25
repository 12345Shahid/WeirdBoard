from rest_framework import serializers
from .models import Takhti, Kaaj

# Serializer for Takhti (Board)
class TakhtiSerializer(serializers.ModelSerializer):
    kaaj_guloo = serializers.StringRelatedField(many=True, read_only=True) # tasks gulo

    class Meta:
        model = Takhti
        fields = ['id', 'naam', 'bunthe_thake', 'kaaj_guloo']

# Serializer for Kaaj (Task)
class KaajSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kaaj
        fields = ['id', 'takhti', 'shuru', 'awastha', 'kab_tak']

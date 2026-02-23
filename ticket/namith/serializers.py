from rest_framework import serializers
from .models import Namith
class NamithSerializer(serializers.ModelSerializer):
    class Meta:
        model = Namith
        fields = '__all__'
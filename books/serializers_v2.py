from rest_framework import serializers
from .models import Book

class BookSerializerV2(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'
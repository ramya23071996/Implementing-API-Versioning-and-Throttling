from rest_framework import viewsets
from .models import Book
from .serializers_v2 import BookSerializerV2

class BookViewSetV2(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializerV2
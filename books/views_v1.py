# books/views_v1.py
from rest_framework import viewsets
from .models import Book
from .serializers import BookSerializer

class BookViewSetV1(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
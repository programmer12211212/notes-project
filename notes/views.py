from rest_framework import generics, permissions
from django.contrib.auth.models import User
from .models import Note
from .serializers import NoteSerializer, RegisterSerializer
from rest_framework.permissions import BasePermission



class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class IsOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.user == request.user

class NoteListCreateView(generics.ListCreateAPIView):
    serializer_class = NoteSerializer

    ordering_fields = ['created_at']
    ordering = ['-created_at']

    def get_queryset(self):
        return Note.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class NoteDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = NoteSerializer
    permission_classes = [IsOwner]

    def get_queryset(self):
        return Note.objects.filter(user=self.request.user)

    

from django.urls import path
from .views import RegisterView, NoteListCreateView, NoteDetailView

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('notes/', NoteListCreateView.as_view()),
    path('notes/<int:pk>/', NoteDetailView.as_view()),
]

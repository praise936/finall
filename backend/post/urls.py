from django.urls import path
from .views import ContactMessageListCreate, ContactMessageDetail

urlpatterns = [
    path('messages/', ContactMessageListCreate.as_view(), name='message-list'),
    path('messages/<int:pk>/', ContactMessageDetail.as_view(), name='message-detail'),
]
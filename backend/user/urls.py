from django.urls import path
from .views import Userview,me
from rest_framework_simplejwt.views import TokenObtainPairView

urlpatterns = [
    path('me/',me.as_view()),
    path('register/',Userview.as_view()),
    path('login/',TokenObtainPairView.as_view()),
]
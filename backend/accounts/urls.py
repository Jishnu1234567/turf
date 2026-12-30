
from django.urls import path
from .views import RegisterView, LoginView

urlpatterns = [
    path(
        'register/<str:role>/',
        RegisterView.as_view(),
        name='register'
    ),
    path(
        'login/<str:role>/',
        LoginView.as_view(),
        name='login'
    ),
]

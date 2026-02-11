from django.urls import path
from django.contrib.auth.views import LoginView,LogoutView
from .views import SignupView
from .views import CustomLoginView
from django.urls import reverse_lazy

app_name ='accounts'

urlpatterns = [
    path('login/', CustomLoginView.as_view(), name='login'),
    path("logout/",LogoutView.as_view(next_page=reverse_lazy("accounts:login")),name="logout"),
    path('signup/',SignupView.as_view(),name='signup'),
]
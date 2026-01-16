from django.urls import path

from users.views import registerView, loginView

urlpatterns = [
    path('login/', loginView.as_view(), name='login'),
    path('register/', registerView.as_view(), name='register')
]
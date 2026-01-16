from django.urls import path

from main.views import dashboard, delete_transaction

urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('<int:pk>/delete/',delete_transaction, name='delete'),


]
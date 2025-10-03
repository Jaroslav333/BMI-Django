from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index-url'),
    path('export_csv', views.export_csv, name='export-csv-url'),
    path('delete_data', views.delete_data, name='delete-data-url'),
    path('message', views.message, name='message-url'),
]


from django.urls import path
from info_app.views import *


urlpatterns =[

    path('', ReadData, name = 'home_page'),
]
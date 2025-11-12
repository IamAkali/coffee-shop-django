from django.urls import path

from .views import (index, category, dish_category, all_dishes, dish_detail,
                    about)

app_name = 'coffee'

urlpatterns = [
    path('', index, name='index'),
    path('category/', category, name='category'),
    path('category/<slug>/', dish_category, name='dish_category'),
    path('dish/', all_dishes, name='all_dishes'),
    path('dish/<int:pk>/', dish_detail, name='dish_detail'),
    path('about', about, name='about')
]


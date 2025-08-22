from django.urls import path
from .views import *

urlpatterns = [
    path('groups/', GroupList.as_view(), name='group-list'),
    path('groups/', CourseList.as_view(), name='course-list'),
    path('groups/', UserList.as_view(), name='user-list'),
    path('groups/', StatisticsList.as_view(), name='statistics-list'),


]

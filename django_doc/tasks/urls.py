from django.urls import path
from . import views
urlpatterns = [
    # path('',views.home, name= 'home'),
    path("",views.home, name='home'),
    path('update_task/<str:pk>/',views.updateTask)
]

from django.urls import path
from . import views 

urlpatterns = [
  path('', views.Home.as_view(), name='home'),
  path('about/', views.about, name='about'),
  path('nfsc/', views.car_index, name='car-index'),
  path('nfsc/<int:car_id>/', views.car_detail, name='car-detail'),
  path('nfsc/create/', views.CarCreate.as_view(), name='car-create'),
  path('nfsc/<int:pk>/update/', views.CarUpdate.as_view(), name='car-update'),
  path('nfsc/<int:pk>/delete/', views.CarDelete.as_view(), name='car-delete'),
  path('nfsc/<int:car_id>/add-modification/', views.add_modification, name='add-modification'),
  path('races/create/', views.RaceCreate.as_view(), name='race-create'),
  path('races/<int:pk>/', views.RaceDetail.as_view(), name='race-detail'),
  path('races/', views.RaceList.as_view(), name='race-index'),
  path('races/<int:pk>/update/', views.RaceUpdate.as_view(), name='race-update'),
  path('races/<int:pk>/delete', views.RaceDelete.as_view(), name='race-delete'),
  path('nfsc/<int:car_id>/associate-race/<int:race_id>/', views.associate_race, name='associate-race'),
  path('nfsc/<int:car_id>/remove-race/<int:race_id>/', views.remove_race, name='remove-race'),
  path('accounts/signup/', views.signup, name='signup'),
]

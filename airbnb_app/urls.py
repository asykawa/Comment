from .views import *
from django.urls import path, include
from rest_framework import routers

router = routers.SimpleRouter()
router.register(r'users', UserProfileListView, basename='users_list')



urlpatterns = [
    path('', include(router.urls)),
    path('register/', UserAPIView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),


    path('property/', PropertyListView.as_view(), name='property_list'),
    path('property/create', PropertyCreateView.as_view(), name='property_create'),
    path('property/<int:pk>/', PropertyDetailView.as_view(), name='property_detail'),

    path('bookings/', BookingListView.as_view(), name='booking_list'),
    path('bookings/create/', BookingCreateView.as_view(), name='booking_create'),
    path('bookings/<int:pk>/', BookingHostConfirmsView.as_view(), name='booking_host_confirms'),

    path('reviews/', ReviewListView.as_view(), name='review_list'),

    path('review/create/', ReviewCreateView.as_view(), name='review_create'),

    path('city/', CityListView.as_view(), name='city_list'),
    path('city/<int:pk>/', CityDetailView.as_view(), name='city_detail'),
]
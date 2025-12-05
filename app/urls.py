from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    EventViewSet,
    RSVPCreateAPIView,
    RSVPUpdateAPIView,
    ReviewCreateAPIView,
    ReviewListAPIView
)

# DRF Router for EventViewSet
router = DefaultRouter()
router.register(r'app', EventViewSet, basename='app')

urlpatterns = [
    # Event CRUD via ViewSet
    path('', include(router.urls)),

    # RSVP Endpoints
    path('app/<int:event_id>/rsvp/', RSVPCreateAPIView.as_view(), name='app-rsvp'),
    path('app/<int:event_id>/rsvp/<int:user_id>/', RSVPUpdateAPIView.as_view(), name='app-rsvp-update'),

    # Review Endpoints
    path('app/<int:event_id>/reviews/', ReviewCreateAPIView.as_view(), name='app-review-create'),
    path('app/<int:event_id>/reviews/list/', ReviewListAPIView.as_view(), name='app-review-list'),
]

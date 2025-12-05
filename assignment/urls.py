from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from app.views import EventViewSet,home

# DRF Router for ViewSet
router = DefaultRouter()
router.register(r'app', EventViewSet, basename='app')

urlpatterns = [
    path('',home),
    path('admin/', admin.site.urls),

    # Router URLs → /api/events/ , /api/events/<id>/
    path('api/', include(router.urls)),

    # Other API endpoints from your app's urls.py  
    path('api/', include('app.urls')),
]

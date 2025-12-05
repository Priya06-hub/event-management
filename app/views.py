from rest_framework import viewsets, permissions, filters
from rest_framework.pagination import PageNumberPagination
from .models import event as Event, rsvp as RSVP, review as Review
from .serializers import EventSerializer, RSVPSerializer, ReviewSerializer
from .permissions import IsOrganizerOrReadOnly, IsInvitedOrPublic
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from django.http import JsonResponse

def home(request):
    return JsonResponse({"message": "API is running!"})


class EventPagination(PageNumberPagination):
    page_size = 5
    page_query_param = 'page'


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all().order_by('-created_at')
    serializer_class = EventSerializer
    pagination_class = EventPagination

    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'location', 'organizer__username']

    def get_permissions(self):
        """
        Custom permission handling:
        - Anyone can view
        - Auth required for create
        - Only organizer can edit/delete
        - Private event → only invited users can view
        """
        if self.action in ['update', 'partial_update', 'destroy']:
            permission_classes = [permissions.IsAuthenticated, IsOrganizerOrReadOnly]
        elif self.action in ['retrieve']:
            permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsInvitedOrPublic]
        else:
            permission_classes = [permissions.IsAuthenticatedOrReadOnly]

        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        serializer.save(organizer=self.request.user)



class RSVPCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, event_id):
        try:
            event = Event.objects.get(id=event_id)
        except Event.DoesNotExist:
            return Response({"detail": "Event not found"}, status=404)

        data = {
            "event": event.id,
            "user": request.user.id,
            "status": request.data.get("status")
        }

        serializer = RSVPSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)


class RSVPUpdateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, event_id, user_id):
        try:
            rsvp = RSVP.objects.get(event_id=event_id, user_id=user_id)
        except RSVP.DoesNotExist:
            return Response({"detail": "RSVP not found"}, status=404)

        if request.user.id != user_id:
            return Response({"detail": "You can update only your own RSVP"}, status=403)

        serializer = RSVPSerializer(rsvp, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)
class ReviewCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, event_id):
        try:
            event = Event.objects.get(id=event_id)
        except Event.DoesNotExist:
            return Response({"detail": "Event not found"}, status=404)

        data = {
            "event": event.id,
            "user": request.user.id,
            "rating": request.data.get("rating"),
            "comment": request.data.get("comment")
        }

        serializer = ReviewSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)


class ReviewListAPIView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request, event_id):
        reviews = Review.objects.filter(event_id=event_id).order_by('-id')
        paginator = PageNumberPagination()
        paginator.page_size = 5
        result = paginator.paginate_queryset(reviews, request)
        serializer = ReviewSerializer(result, many=True)
        return paginator.get_paginated_response(serializer.data)

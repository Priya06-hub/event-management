
from requests import request
from rest_framework import permissions


class IsOrganizerOrReadOnly(permissions.BasePermission):
    """
    Only the organizer can edit or delete an event. Others read-only.
    """
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.organizer == request.user


class IsInvitedOrPublic(permissions.BasePermission):
    """
    Allow access if event is public or user is invited or organizer.
    This is used for retrieving event details and listing private events.
    """
    def has_object_permission(self, request, view, obj):
    # obj is an Event instance
        if obj.is_public:
           return True
        if obj.organizer == request.user:
            return True
        return request.user in obj.invited.all()
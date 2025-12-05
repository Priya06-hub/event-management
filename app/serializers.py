from rest_framework import serializers
from django.contrib.auth.models import User
from .models import event, userprofile, rsvp, review


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']


class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = userprofile
        fields = ['user', 'full_name', 'bio', 'location', 'profile_picture']


class EventSerializer(serializers.ModelSerializer):
    organizer = UserSerializer(read_only=True)
    invited = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), many=True, required=False)
    class Meta:
        model = event
        fields = ['id','title','description','organizer','location','start_time','end_time','is_public','invited','created_at','updated_at']
        read_only_fields = ['created_at','updated_at','organizer']




def create(self, validated_data):
    invited_data = validated_data.pop('invited', [])
    request = self.context.get('request')
    events = event.objects.create(organizer=request.user, **validated_data)
    if invited_data:
      event.invited.set(invited_data)
    return events




def update(self, instance, validated_data):
    invited_data = validated_data.pop('invited', None)
    for attr, value in validated_data.items():
        setattr(instance, attr, value)
    if invited_data is not None:
        instance.invited.set(invited_data)
    instance.save()
    return instance



class RSVPSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = rsvp
        fields = ['id','event','user','status','updated_at']
        read_only_fields = ['updated_at','user']


def create(self, validated_data):
    request = self.context.get('request')
    validated_data['user'] = request.user
    return super().create(validated_data)




class ReviewSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = review
        fields = ['id','event','user','rating','comment','created_at']
        read_only_fields = ['created_at','user']




def create(self, validated_data):
    request = self.context.get('request')
    validated_data['user'] = request.user
    return super().create(validated_data)
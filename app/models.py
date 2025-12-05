from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
# Create your models here.

class userprofile(models.Model):
    fullname=models.CharField(max_length=100)
    bio=models.TextField(blank=True,null=True)
    location=models.CharField(max_length=100,blank=True)
    profile_pic=models.ImageField(upload_to='profile_pics/',blank=True,null=True)
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    def __str__(self):
        return self.fullname

class event(models.Model):
    title=models.CharField(max_length=200)
    description=models.TextField()
    organizer=models.ForeignKey(User,on_delete=models.CASCADE,related_name='organized_events')
    location=models.CharField(max_length=100,blank=True)
    start_time=models.DateTimeField(default=timezone.now)
    end_time=models.DateTimeField()
    is_public=models.BooleanField(default=True)
    invited=models.ManyToManyField(User,related_name='invited_events',blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.title

class rsvp:
    event=models.ForeignKey(event,on_delete=models.CASCADE)
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    status=models.CharField(max_length=20,choices=[('Going','Going'),('Not Going','Not Going'),('Maybe','Maybe')])
    def __str__(self):
        return self.status
    
class review(models.Model):
    event=models.ForeignKey(event,on_delete=models.CASCADE)
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    rating=models.IntegerField()
    comment=models.TextField(blank=True)
    def __str__(self):
        return f"{self.event.title} - {self.user.username}  {self.rating}"
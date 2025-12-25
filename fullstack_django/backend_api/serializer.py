from rest_framework import serializers
from .models import UserAPI, UserAPI


class UserSerialaizer(serializers.ModelSerializer):
    class Meta:
        model = UserAPI
        fields = [ 'userStatus','userID','userImage','name','lastName','gender','dateBirth','email']
        
        
    
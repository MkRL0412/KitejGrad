from django.shortcuts import render
from rest_framework.views import APIView
from .models import UserAPI
from .serializer import UserSerialaizer
from rest_framework.response import Response

class userView(APIView):
    def get(self,requset):
        output = [
            {
                'userStatus': output.userStatus,
                'userID': output.userID,
                'userImage': output.userImage,
                'name': output.name,
                'lastName': output.lastName,
                'gender': output.gender,
                'dateBirth': output.dateBirth,
                'email': output.email,
            } for output in UserAPI.objects.all()
        ]
        return Response(output)
    
    def post(self, request):
        serializer = UserSerialaizer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data)


# Create your views here.

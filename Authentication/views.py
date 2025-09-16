from django.shortcuts import render

# Create your views here.
from rest_framework import permissions
from rest_framework.views import APIView
from rest_framework.authtoken.models import Token
from rest_framework import status
from rest_framework.response import Response
from .serializers import SignUpSerializer,LoginSerializer
from django.contrib.auth import authenticate

# Create your views here.
class SignUpAPIView(APIView):
    '''This api will handle signup'''
    #don't check the token
    permission_classes=[permissions.AllowAny]
    def post(self,request):
        serializer=SignUpSerializer(data=request.data)
        if serializer.is_valid():
            """if the validation success, it will create new user"""
            user=serializer.save()
            token,created=Token.objects.get_or_create(user=user)
            return Response({
                "user_id":user.id,
                "username":user.username,
                "token":token.key,
                "role":user.groups.all()[0].id if user.groups.exists() else None
            },status=status.HTTP_201_CREATED)
        else:
            res={'status':status.HTTP_400_BAD_REQUEST,
                 'data':serializer.errors}
            return Response(res,status=status.HTTP_400_BAD_REQUEST)
class LoginAPIView(APIView):
    """This api will handle login and return token for authenticate user.""" 
    permission_classes = [permissions.AllowAny] # Allow unauthenticated access for login access 
    def post(self,request):
        serializer = LoginSerializer(data = request.data)
        if serializer.is_valid():
            username = serializer.validated_data["username"] 
            password = serializer.validated_data["password"]
            user = authenticate(request, username=username, password=password) 
            if user is not None:
                """We are reterving the token for authenticated user.""" 
                token = Token.objects.get(user=user)
                response = {
                "status": status.HTTP_200_OK, 
                "message": "success", 
                "username": user.username,
                "role": user.groups.all()[0].id if user.groups.exists() else None,
                "data": {
                        "Token" : token.key
                        }
                }
                return Response(response, status = status.HTTP_200_OK) 
            else :
                response = {
                "status": status.HTTP_401_UNAUTHORIZED, 
                "message": "Invalid Email or Password",
                }
            return Response(response, status = status.HTTP_401_UNAUTHORIZED)
        response = {
                    "status": status.HTTP_400_BAD_REQUEST, 
                    "message": "bad request",
                    "data": serializer.errors
                    }
        return Response(response, status = status.HTTP_400_BAD_REQUEST)
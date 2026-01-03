from django.shortcuts import render
from rest_framework import generics, status, permissions
from . models import *
from . serializers import *
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class ProfileView(generics.RetrieveUpdateAPIView):
    queryset = User.objects.all()
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user
    
class LogoutView(APIView):
    def post(self, request):
        
        refresh_token = request.data.get('refresh')
        if not refresh_token:
            raise Response({"detail":"Refresh-Token is Required"}, status=status.HTTP_400_BAD_REQUEST)
        try:
            token = RefreshToken(refresh_token)
            token.blacklist()
        except TokenError:
            raise Response({"detail":"Invalid Or Expired Token"}, status=status.HTTP_400_BAD_REQUEST)
        
        return Response({"detail":"Logout Successfully"},status=status.HTTP_205_RESET_CONTENT)
    

class PasswordChangeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = ChangePasswordSerializer(
            data=request.data,
            context={'request': request}
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {"detail": "Password changed successfully"},
            status=status.HTTP_200_OK
        )
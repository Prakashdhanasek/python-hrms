# from rest_framework.serializers import ModelSerializer
# from app1.models import *


# class LogSerializer(ModelSerializer):

#     class Meta:
#         model = Punch
#         fields = '__all__'

# class UserSerializer(ModelSerializer):
#     class Meta:

#         model = User
#         fields = ['id' , 'username', 'email','empid','emptype','status','department','role']
        

# # SERIALIZER FOR HRMS MOBILE APP
# from rest_framework import serializers, generics, status
# from rest_framework.response import Response
# from rest_framework.permissions import AllowAny
# from rest_framework_simplejwt.tokens import RefreshToken
# from django.contrib.auth import get_user_model
# from django.contrib.auth.hashers import check_password
# from django.utils.timezone import now

# User = get_user_model()


# class LoginSerializer(serializers.Serializer):
#     email = serializers.EmailField()
#     password = serializers.CharField(write_only=True)

#     def validate(self, attrs):
#         email = attrs.get('email')
#         password = attrs.get('password')

#         try:
#             user = User.objects.get(email=email)
#         except User.DoesNotExist:
#             raise serializers.ValidationError("Invalid email or password")

#         # Validate password hash
#         if not check_password(password, user.password):
#             raise serializers.ValidationError("Invalid email or password")

#         # Check role and status
#         if user.role == "Employee" and user.status not in ["Active", "Onboarding"]:
#             raise serializers.ValidationError("Inactive employee account")

#         attrs['user'] = user
#         return attrs
    

# class ForgotPasswordSerializer(serializers.Serializer):
#     email = serializers.EmailField()

# class VerifyOTPSerializer(serializers.Serializer):
#     email = serializers.EmailField()
#     otp = serializers.CharField()

# class ResetPasswordSerializer(serializers.Serializer):
#     email = serializers.EmailField()
#     otp = serializers.CharField()
#     new_password = serializers.CharField()
#     confirm_password = serializers.CharField()

#     def validate(self, attrs):
#         if attrs['new_password'] != attrs['confirm_password']:
#             raise serializers.ValidationError("New password and confirm password do not match")
#         return attrs
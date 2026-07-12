from rest_framework import serializers
from .models import UserProfile
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'phone_number','email', 'password','status']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        refresh['status'] = instance.status
        refresh['username'] = instance.username

        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
                'status': instance.status,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }
class UserListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username','email']


class UserDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username','email','phone_number','status']

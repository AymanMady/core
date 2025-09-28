from rest_framework import serializers
from .models import User
from utils.validator import validate_phone_number

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    avatar = serializers.ImageField(use_url=True, required=False)

    class Meta:
        model = User
        fields = ('id', 'username', 'phone_number', 'avatar', 'password', 'client')

    def create(self, validated_data):
        avatar_data = validated_data.pop('avatar', None)
        phone_number = validate_phone_number(validated_data['phone_number'])
        user = User.objects.create(
            username=validated_data['username'],
            phone_number=phone_number,
        )
        
        if avatar_data:
            user.avatar = avatar_data

        user.set_password(validated_data['password'])
        user.save()
        return user
    

    def update(self, instance, validated_data):
        # Handle updates for existing instance
        avatar_data = validated_data.pop('avatar', None)
        phone_number = validate_phone_number(validated_data.get('phone_number', instance.phone_number))

        instance.username = validated_data.get('username', instance.username)
        instance.phone_number = phone_number

        if avatar_data:
            instance.avatar = avatar_data

        instance.set_password(validated_data.get('password', instance.password))
        instance.save()
        return instance


class LoginSerializer(serializers.Serializer):
    phone_number = serializers.CharField()
    password = serializers.CharField(write_only=True)


from rest_framework import serializers
from .models import User

#This serializer is stricly for registering a User
class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    first_name = serializers.CharField(required=False, allow_null=True)
    last_name = serializers.CharField(required=False, allow_null=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'first_name', 'last_name']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            #first_name is optional, so if there's no first name then leave it blank
            first_name=validated_data.get('first_name', ''),
            #last_name is optional, so if there's last name then leave it blank
            last_name=validated_data.get('last_name', ''),
        )
        return user
    
#This serializer is for getting users
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']


#This serializer is for updating a user's profile
class UpdateUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name']

    # def update(self, instance, validated_data):
    #     # Update the fields of the instance with validated_data
    #     for attr, value in validated_data.items():
    #         setattr(instance, attr, value)

    #     # Save the updated instance
    #     instance.save()

    #     return instance
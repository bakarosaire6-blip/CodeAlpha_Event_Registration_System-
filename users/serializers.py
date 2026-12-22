from django.contrib.auth import get_user_model
from rest_framework import serializers

User = get_user_model()

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ("id", "username", "email", "password", "is_organizer")

    def create(self, validated_data):
        return User.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email", ""),
            password=validated_data["password"],
            is_organizer=validated_data.get("is_organizer", False),
        )

    
class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id" ,"username", "email", "is_organizer")
        read_only_fields = fields

        
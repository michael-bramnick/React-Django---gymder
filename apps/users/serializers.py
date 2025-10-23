from rest_framework import serializers

from apps.utils.serializers import TagSerializer

from .models import User


class UserSerializer(serializers.ModelSerializer):
    uuid = serializers.UUIDField(format='hex', read_only=True)
    identifier = serializers.CharField(read_only=True)

    class Meta:
        model = User
        fields = (
            'uuid',
            'identifier'
        )

    def update(self, instance, validated_data):
        # No personal information to update
        return instance

    def save(self, *args, **kwargs):
        if self.instance is None:
            raise Exception('No instance')
        
        self.instance = self.update(
            self.instance, 
            self.validated_data)

        return self.instance


class DetailedUserSerializer(UserSerializer):
    tags = TagSerializer(many=True, read_only=True)

    class Meta:
        model = User
        fields = UserSerializer.Meta.fields + ('tags',)


class MobileUserSerializer(serializers.ModelSerializer):
    uuid = serializers.UUIDField(format='hex', read_only=True)
    token = serializers.CharField(read_only=True, source='auth_token.key')

    class Meta:
        model = User
        fields = (
            'uuid',
            'identifier',
            'token'
        )

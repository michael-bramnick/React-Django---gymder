from rest_framework import serializers

from .models import Tag

# Address serializers removed to eliminate personal location information


class TagSerializer(serializers.ModelSerializer):
    """
    Tag serializer
    Do not use this to attach tags to the activity
    """
    uuid = serializers.UUIDField(format='hex', read_only=True)
    title = serializers.CharField(max_length=50)

    class Meta:
        model = Tag
        fields = (
            'uuid',
            'title'
        )

    def save(self, **kwargs):
        title = self.validated_data.get('title')

        self.instance, _ = Tag.objects.get_or_create(title=title)

        return self.instance

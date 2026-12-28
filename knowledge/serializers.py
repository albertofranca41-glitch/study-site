from rest_framework import serializers

from .models import Note, Subject, Topic


class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = '__all__'


class TopicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Topic
        fields = '__all__'


class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = '__all__'
        
class NestedNoteSerializer(NoteSerializer):
    topic = serializers.PrimaryKeyRelatedField(read_only=True)
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Note, Subject, Topic
from .serializers import (
    NestedNoteSerializer,
    NoteSerializer,
    SubjectSerializer,
    TopicSerializer,
)


class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer

    @action(detail=True, methods=['get', 'post'], url_path='topics')
    def topics(self, request, pk=None):
        subject = self.get_object()

        if request.method == 'GET':
            serializer = TopicSerializer(subject.topics.all(), many=True)
            return Response(serializer.data)

        data = request.data.copy()
        data['subject'] = str(subject.pk)

        serializer = TopicSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data, status=status.HTTP_201_CREATED)


class TopicViewSet(viewsets.ModelViewSet):
    queryset = Topic.objects.all()
    serializer_class = TopicSerializer

    def get_serializer_class(self):
        if self.action == 'notes':
            return NestedNoteSerializer
        return super().get_serializer_class()

    @action(detail=True, methods=['get', 'post'], url_path='notes')
    def notes(self, request, pk=None):
        topic = self.get_object()

        if request.method == 'GET':
            serializer = self.get_serializer(topic.notes.all(), many=True)
            return Response(serializer.data)

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(topic=topic)

        return Response(serializer.data, status=status.HTTP_201_CREATED)


class NoteViewSet(viewsets.ModelViewSet):
    queryset = Note.objects.all()
    serializer_class = NoteSerializer

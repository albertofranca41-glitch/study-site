from rest_framework.routers import DefaultRouter

from .views import NoteViewSet, SubjectViewSet, TopicViewSet

router = DefaultRouter()
router.register(r'subjects', SubjectViewSet, basename='subject')
router.register(r'topics', TopicViewSet, basename='topic')
router.register(r'notes', NoteViewSet, basename='note')

urlpatterns = router.urls
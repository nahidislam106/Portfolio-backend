from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    PersonalDataViewSet, ExperienceViewSet, EducationViewSet,
    SkillViewSet, ProjectViewSet, BlogViewSet, contact_message
)

router = DefaultRouter()
router.register(r'personal-data', PersonalDataViewSet, basename='personal-data')
router.register(r'experiences', ExperienceViewSet, basename='experience')
router.register(r'education', EducationViewSet, basename='education')
router.register(r'skills', SkillViewSet, basename='skill')
router.register(r'projects', ProjectViewSet, basename='project')
router.register(r'blogs', BlogViewSet, basename='blog')

urlpatterns = [
    path('', include(router.urls)),
    path('contact/', contact_message, name='contact'),
]

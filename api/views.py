from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import PersonalData, Experience, Education, Skill, Project, Blog, ContactMessage
from .serializers import (
    PersonalDataSerializer, ExperienceSerializer, EducationSerializer,
    SkillSerializer, ProjectSerializer, BlogSerializer, ContactMessageSerializer
)


class PersonalDataViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for personal data.
    Returns the first/latest personal data entry.
    """
    queryset = PersonalData.objects.all()
    serializer_class = PersonalDataSerializer

    def list(self, request, *args, **kwargs):
        # Return only the first personal data entry
        personal_data = PersonalData.objects.first()
        if personal_data:
            serializer = self.get_serializer(personal_data, context={'request': request})
            return Response(serializer.data)
        return Response({}, status=status.HTTP_404_NOT_FOUND)


class ExperienceViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for work experiences.
    """
    queryset = Experience.objects.all()
    serializer_class = ExperienceSerializer


class EducationViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for education.
    """
    queryset = Education.objects.all()
    serializer_class = EducationSerializer


class SkillViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for skills.
    """
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer


class ProjectViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for projects.
    """
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer


class BlogViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for blogs.
    """
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer


@api_view(['POST'])
def contact_message(request):
    """
    API endpoint to handle contact form submissions.
    """
    serializer = ContactMessageSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(
            {'success': True, 'message': 'Message sent successfully!'},
            status=status.HTTP_201_CREATED
        )
    return Response(
        {'success': False, 'errors': serializer.errors},
        status=status.HTTP_400_BAD_REQUEST
    )

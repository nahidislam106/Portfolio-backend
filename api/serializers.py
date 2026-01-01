from rest_framework import serializers
from .models import PersonalData, Experience, Education, Skill, Project, Blog, ContactMessage


class PersonalDataSerializer(serializers.ModelSerializer):
    profile = serializers.SerializerMethodField()

    class Meta:
        model = PersonalData
        fields = [
            'id', 'name', 'profile', 'designation', 'description',
            'email', 'phone', 'address', 'github', 'facebook',
            'linkedin', 'twitter', 'stack_overflow', 'leetcode',
            'dev_username', 'resume', 'created_at', 'updated_at'
        ]

    def get_profile(self, obj):
        if obj.profile:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.profile.url)
            return obj.profile.url
        return '/profile.png'


class ExperienceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Experience
        fields = ['id', 'title', 'company', 'duration', 'order', 'created_at', 'updated_at']


class EducationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Education
        fields = ['id', 'title', 'duration', 'institution', 'order', 'created_at', 'updated_at']


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ['id', 'name', 'order', 'created_at', 'updated_at']


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ['id', 'name', 'description', 'tools', 'role', 'code', 'demo', 'order', 'created_at', 'updated_at']


class BlogSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = ['id', 'title', 'description', 'url', 'cover_image', 'published_at', 'reading_time_minutes', 'tags', 'created_at', 'updated_at']


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ['id', 'name', 'email', 'message', 'created_at']
        read_only_fields = ['id', 'created_at']

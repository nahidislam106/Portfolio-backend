#!/usr/bin/env python
"""
Initial data setup script for portfolio
Run this after migrations to populate the database with initial data
"""

from api.models import PersonalData, Skill
from datetime import datetime
from django.utils import timezone

def setup_initial_data():
    print("Setting up initial data...")
    
    # Create Personal Data (only if none exists)
    if not PersonalData.objects.exists():
        personal_data = PersonalData.objects.create(
            name="Nahid Islam",
            designation="Software Developer",
            description="My name is Nahid Islam. I am a professional and enthusiastic programmer in my daily life. I am a quick learner with a self-learning attitude. I love to learn and explore new technologies and am passionate about problem-solving. I love almost all the stacks of web application development and love to make the web more open to the world. My core skill is based on JavaScript and I love to do most of the things using JavaScript. I am available for any kind of job opportunity that suits my skills and interests.",
            email="nahidislam@example.com",
            phone="",
            address="",
            github="https://github.com/nahidislam106",
            facebook="https://web.facebook.com/Nahid.Islam.2302106",
            linkedin="https://www.linkedin.com/in/nahidislamecehstu/",
            twitter="",
            stack_overflow="",
            leetcode="",
            dev_username="",
            resume="https://docs.google.com/document/d/1P4PpzOUK0XAAJGkTRrvVKjO8iSnRuI-uQvNkhf1KIQE/edit?usp=sharing"
        )
        print(f"✓ Created personal data for {personal_data.name}")
    else:
        print("✓ Personal data already exists, skipping...")
    
    # Add common skills
    if not Skill.objects.exists():
        skills = [
            'HTML', 'CSS', 'Javascript', 'Typescript', 'React', 'Next JS',
            'Tailwind', 'MongoDB', 'MySQL', 'PostgreSQL', 'Git', 'AWS',
            'Bootstrap', 'Docker', 'Python', 'Django', 'Node JS', 'Express',
            'Figma', 'Firebase'
        ]
        
        for index, skill_name in enumerate(skills):
            Skill.objects.create(name=skill_name, order=index)
        
        print(f"✓ Created {len(skills)} skills")
    else:
        print("✓ Skills already exist, skipping...")
    
    print("\n✅ Initial data setup complete!")
    print("\nNext steps:")
    print("1. Go to http://localhost:8000/admin")
    print("2. Add your Experience, Education, Projects, and Blogs")
    print("3. Update Personal Data with your actual information")
    print("4. Your portfolio is ready!")

if __name__ == "__main__":
    import os
    import django
    
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_backend.settings')
    django.setup()
    
    setup_initial_data()

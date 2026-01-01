import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_backend.settings')
django.setup()

from api.models import PersonalData, Skill

# Create Personal Data if it doesn't exist
if not PersonalData.objects.exists():
    PersonalData.objects.create(
        name="Nahid Islam",
        designation="Software Developer",
        description="My name is Nahid Islam. I am a professional and enthusiastic programmer in my daily life. I am a quick learner with a self-learning attitude. I love to learn and explore new technologies and am passionate about problem-solving. I love almost all the stacks of web application development and love to make the web more open to the world. My core skill is based on JavaScript and I love to do most of the things using JavaScript. I am available for any kind of job opportunity that suits my skills and interests.",
        email="nahidislam@example.com",
        github="https://github.com/nahidislam106",
        facebook="https://web.facebook.com/Nahid.Islam.2302106",
        linkedin="https://www.linkedin.com/in/nahidislamecehstu/",
        resume="https://docs.google.com/document/d/1P4PpzOUK0XAAJGkTRrvVKjO8iSnRuI-uQvNkhf1KIQE/edit?usp=sharing"
    )
    print("✓ Created personal data for Nahid Islam")
else:
    print("✓ Personal data already exists")
    
# Add common skills
if not Skill.objects.exists():
    skills = ['HTML', 'CSS', 'Javascript', 'Typescript', 'React', 'Next JS', 'Tailwind', 'MongoDB', 'MySQL', 'PostgreSQL', 'Git', 'AWS', 'Bootstrap', 'Docker', 'Python', 'Django']
    for index, skill_name in enumerate(skills):
        Skill.objects.create(name=skill_name, order=index)
    print(f"✓ Created {len(skills)} skills")
else:
    print("✓ Skills already exist")

print("\n✅ Setup complete! Now you can:")
print("1. Access frontend: http://localhost:3000")
print("2. Access admin: http://localhost:8000/admin")
print("3. Create superuser to login: python manage.py createsuperuser")

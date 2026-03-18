"""
Script to populate the database with initial portfolio data
Run this after migrations: python manage.py shell < populate_db.py
"""

from portfolio.models import Project, Skill, Experience, Certification

# Clear existing data
print("Clearing existing data...")
Project.objects.all().delete()
Skill.objects.all().delete()
Experience.objects.all().delete()
Certification.objects.all().delete()

print("Creating projects...")
# Create Projects
Project.objects.create(
    title="Library System Console App",
    description="Built an automated library management system that reduced logging errors from 20% to less than 5%. Features include book cataloging, borrower management, and automated notifications.",
    impact="Reduced logging errors by 75% (from 20% to less than 5%)",
    technologies="Python, Console UI, Data Management",
    github_url="https://github.com/Johnz010823",
    order=1
)

print("Creating skills...")
# Create Skills - Programming Languages
Skill.objects.create(name="Python", category="language", proficiency=90, order=1)
Skill.objects.create(name="JavaScript", category="language", proficiency=75, order=2)
Skill.objects.create(name="HTML/CSS", category="language", proficiency=85, order=3)

# Create Skills - Frameworks & Tools
Skill.objects.create(name="Django", category="framework", proficiency=85, order=1)
Skill.objects.create(name="Bootstrap", category="framework", proficiency=80, order=2)
Skill.objects.create(name="GitHub", category="framework", proficiency=75, order=3)

# Create Skills - Database
Skill.objects.create(name="SQLite", category="database", proficiency=80, order=1)
Skill.objects.create(name="MySQL (Basic)", category="database", proficiency=60, order=2)

# Create Skills - Other
Skill.objects.create(name="Debugging", category="other", proficiency=85, order=1)
Skill.objects.create(name="UI/UX Basics", category="other", proficiency=75, order=2)
Skill.objects.create(name="Version Control (Git)", category="other", proficiency=80, order=3)
Skill.objects.create(name="Problem Solving", category="other", proficiency=90, order=4)
Skill.objects.create(name="Clean Code", category="other", proficiency=85, order=5)
Skill.objects.create(name="Agile Methods", category="other", proficiency=70, order=6)

print("Creating experiences...")
# Create Experience
Experience.objects.create(
    title="Academic Projects - Django Applications & Python Apps",
    description="Developed multiple web applications using Django framework, implementing RESTful APIs, database models, and front-end interfaces. Gained hands-on experience with full-stack development.",
    order=1
)

Experience.objects.create(
    title="Freelance Development - Client Communication & Web Tasks",
    description="Collaborated with clients to deliver custom web solutions, managing requirements, timelines, and implementing responsive designs. Enhanced communication and project management skills.",
    order=2
)

Experience.objects.create(
    title="Hands-on Coding - Python & GitHub Projects",
    description="Actively contributing to open-source projects and maintaining personal repositories with clean, documented code. Focused on writing maintainable and efficient solutions.",
    order=3
)

print("Creating certifications...")
# Create Certifications
Certification.objects.create(
    title="Python Skill Up",
    issuer="GeeksforGeeks",
    order=1
)

Certification.objects.create(
    title="Django Basics & Web Development",
    issuer="Tutorial Series",
    order=2
)

print("✅ Database populated successfully!")
print("\nCreated:")
print(f"- {Project.objects.count()} Projects")
print(f"- {Skill.objects.count()} Skills")
print(f"- {Experience.objects.count()} Experience entries")
print(f"- {Certification.objects.count()} Certifications")
print("\nYou can now run the server: python manage.py runserver")

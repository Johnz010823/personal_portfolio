from django.test import TestCase, Client
from django.urls import reverse
from .models import Project, Skill, Experience, Certification, ContactMessage


class PortfolioModelsTest(TestCase):
    """Test portfolio models"""
    
    def setUp(self):
        """Set up test data"""
        self.project = Project.objects.create(
            title="Test Project",
            description="A test project description",
            impact="Test impact",
            technologies="Python, Django",
            order=1
        )
        
        self.skill = Skill.objects.create(
            name="Python",
            category="language",
            proficiency=90,
            order=1
        )
        
        self.experience = Experience.objects.create(
            title="Test Experience",
            description="Test description",
            order=1
        )
        
        self.certification = Certification.objects.create(
            title="Test Certification",
            issuer="Test Issuer",
            order=1
        )
    
    def test_project_creation(self):
        """Test project model"""
        self.assertEqual(self.project.title, "Test Project")
        self.assertEqual(str(self.project), "Test Project")
    
    def test_skill_creation(self):
        """Test skill model"""
        self.assertEqual(self.skill.name, "Python")
        self.assertEqual(self.skill.proficiency, 90)
        self.assertEqual(self.skill.category, "language")
    
    def test_experience_creation(self):
        """Test experience model"""
        self.assertEqual(self.experience.title, "Test Experience")
        self.assertEqual(str(self.experience), "Test Experience")
    
    def test_certification_creation(self):
        """Test certification model"""
        self.assertEqual(self.certification.title, "Test Certification")
        self.assertEqual(str(self.certification), "Test Certification")


class PortfolioViewsTest(TestCase):
    """Test portfolio views"""
    
    def setUp(self):
        """Set up test client"""
        self.client = Client()
    
    def test_home_page_loads(self):
        """Test home page loads successfully"""
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'portfolio/home.html')
    
    def test_home_page_context(self):
        """Test home page has correct context"""
        response = self.client.get(reverse('home'))
        self.assertIn('projects', response.context)
        self.assertIn('skills', response.context)
        self.assertIn('experiences', response.context)
        self.assertIn('certifications', response.context)
        self.assertIn('contact_form', response.context)


class ContactFormTest(TestCase):
    """Test contact form functionality"""
    
    def setUp(self):
        """Set up test client"""
        self.client = Client()
    
    def test_contact_form_submission(self):
        """Test contact form submission"""
        data = {
            'name': 'Test User',
            'email': 'test@example.com',
            'subject': 'Test Subject',
            'message': 'Test message content'
        }
        response = self.client.post(reverse('contact_submit'), data)
        
        # Check redirect
        self.assertEqual(response.status_code, 302)
        
        # Check message was saved
        self.assertEqual(ContactMessage.objects.count(), 1)
        message = ContactMessage.objects.first()
        self.assertEqual(message.name, 'Test User')
        self.assertEqual(message.email, 'test@example.com')
    
    def test_contact_form_invalid_data(self):
        """Test contact form with invalid data"""
        data = {
            'name': 'Test User',
            'email': 'invalid-email',  # Invalid email
            'subject': 'Test Subject',
            'message': 'Test message'
        }
        response = self.client.post(reverse('contact_submit'), data)
        
        # Should not create a message with invalid data
        self.assertEqual(ContactMessage.objects.count(), 0)

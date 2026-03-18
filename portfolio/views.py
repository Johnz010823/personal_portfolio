from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Project, Skill, Experience, Certification, ContactMessage
from .forms import ContactForm

def home(request):
    """Main portfolio page view"""
    context = {
        'projects': Project.objects.all(),
        'skills': Skill.objects.all(),
        'experiences': Experience.objects.all(),
        'certifications': Certification.objects.all(),
        'contact_form': ContactForm(),
    }
    return render(request, 'portfolio/home.html', context)


def contact_submit(request):
    """Handle contact form submission"""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you for your message! I will get back to you soon.')
            return redirect('home')
        else:
            messages.error(request, 'Please correct the errors below.')
    return redirect('home')

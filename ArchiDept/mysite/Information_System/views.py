from django.shortcuts import render
from django.shortcuts import redirect
from django.contrib.auth import logout

# 🏠 Dashboard page
def dashboard(request):
    student_info = {
        'name': 'Lee Yan Alcantara',
        'number': '2311430',
        'course': 'Architecture',
        'ay': '2025-2026',
        'individual': 60,
        'integration': 70,
        'overall': 80,
    }
    return render(request, 'dashboard.html', student_info)


# 📘 Individual Courses page
def individual_page(request):
    subjects = [
        {'name': 'Theory of Structure', 'score': 75},
        {'name': 'Building Technology', 'score': 68},
        {'name': 'Design Principles', 'score': 82},
        {'name': 'History of Architecture', 'score': 90},
        {'name': 'Architectural Graphics', 'score': 79},
    ]
    context = {
        'page_title': 'Individual Courses',
        'subjects': subjects,
        'student_name': 'Lee Yan Alcantara',
    }
    return render(request, 'individual.html', context)


# 🧩 Integration Page
def integration_page(request):
    projects = [
        {'name': 'Architectural Design Project 1', 'score': 78},
        {'name': 'Architectural Design Project 2', 'score': 85},
        {'name': 'Urban Planning Integration', 'score': 81},
    ]
    context = {
        'page_title': 'Integration Courses',
        'projects': projects,
        'student_name': 'Lee Yan Alcantara',
    }
    return render(request, 'integration.html', context)


# 📊 Overall Performance Page
def overall_page(request):
    performance = {
        'average_score': 78,
        'rank': 5,
        'remarks': 'Very Good Performance',
        'progress': [60, 65, 70, 75, 78, 80],
    }
    context = {
        'page_title': 'Overall Performance',
        'student_name': 'Lee Yan Alcantara',
        'performance': performance,
    }
    return render(request, 'overall.html', context)

#Student Profile

def profile(request):
    return render(request, 'profile.html')

def logout_view(request):
    """Logs out the current user and redirects to the login page."""
    logout(request)
    return redirect('login')  # make sure you have a 'login' route defined



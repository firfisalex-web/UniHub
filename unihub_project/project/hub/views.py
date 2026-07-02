import os
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import University, Department, Course, Document

# 1. ΑΡΧΙΚΗ ΣΕΛΙΔΑ (INDEX)
def index_view(request):
    universities = University.objects.all()
    departments = Department.objects.all()
    return render(request, 'hub/home.html', {
        'universities': universities,
        'departments': departments
    })

# 2. ΠΡΟΒΟΛΗ ΜΑΘΗΜΑΤΩΝ ΤΜΗΜΑΤΟΣ (DEPARTMENT DETAIL)
def department_courses_view(request, department_id):
    department = get_object_or_404(Department, id=department_id)
    courses = Course.objects.filter(department=department).order_by('year', 'semester', 'name')
    return render(request, 'hub/department_detail.html', {
        'department': department,
        'courses': courses
    })

# 3. ΔΙΑΧΕΙΡΙΣΗ ΥΛΙΚΟΥ ΜΑΘΗΜΑΤΟΣ (UPLOAD / DOWNLOAD)
def upload_document_view(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    
    if request.method == 'POST':
        title = request.POST.get('title')
        doc_type = request.POST.get('doc_type')
        uploaded_file = request.FILES.get('file')
        
        if not title or not uploaded_file:
            return JsonResponse({'success': False, 'error': 'Παρακαλώ συμπληρώστε όλα τα πεδία.'})
            
        document = Document.objects.create(
            title=title,
            doc_type=doc_type,
            file=uploaded_file,
            course=course
        )
        return JsonResponse({'success': True})

    documents = Document.objects.filter(course=course).order_by('-upload_date')
    return render(request, 'hub/upload_document.html', {
        'course': course,
        'documents': documents
    })

# 4. ΠΡΟΦΙΛ ΧΡΗΣΤΗ
@login_required
def profile_view(request):
    return render(request, 'hub/profile.html', {'user': request.user})

# 5. ΣΥΝΔΕΣΗ (LOGIN)
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect('hub:index')
    else:
        form = AuthenticationForm()
    return render(request, 'hub/login.html', {'form': form})

# 6. ΑΠΟΣΥΝΔΕΣΗ (LOGOUT)
def logout_view(request):
    auth_logout(request)
    return redirect('hub:index')

# 7. ΕΓΓΡΑΦΗ (SIGNUP)
def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect('hub:index')
    else:
        form = UserCreationForm()
    return render(request, 'hub/register.html', {'form': form})
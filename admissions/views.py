from .models import StudentProfile, AdmissionApplication, Session, Course
from .models import StudentProfile
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.db import models
from django.contrib.auth import authenticate, login, logout
from .models import AdmissionApplication
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.cache import cache_control
def home(request):
    return render(request, 'admissions/home.html')

@login_required
def dashboard(request):
    # Fetch the application for the logged-in user, if it exists
    applications = AdmissionApplication.objects.filter(user=request.user)
    return render(request, 'admissions/dashboard.html', {'applications': applications})

# Add this to your existing views
def custom_admin_login(request):
    return render(request, 'admissions/admin_login.html')

def add_session(request):
    if request.method == "POST":
        # Get the value from the HTML form input (name="session_name")
        new_session = request.POST.get('session_name')
        
        # Save to the database using your model's field 'session_name'
        Session.objects.create(session_name=new_session)
        
        # Redirect to the show session page after saving
        return redirect('show_session')
        
    return render(request, 'admissions/add_session.html')


# --- SHOW SESSION VIEW ---
from .models import Session

def show_session(request):
    # Fetch all sessions from the database
    all_sessions = Session.objects.all().order_by('-id')
    
    context = {
        'sessions': all_sessions  # This exact name must match the HTML loop!
    }
    return render(request, 'admissions/show_session.html', context)

def add_course(request):
    if request.method == "POST":
        # We will add the save logic here next!
        pass 
    
    # 1. Fetch all sessions from the database
    all_sessions = Session.objects.all().order_by('-id')
    
    # 2. Pass them to the template
    context = {
        'sessions': all_sessions
    }
    
    return render(request, 'admissions/add_course.html', context)

def show_courses(request):
    courses = Course.objects.all().order_by('-id')
    context = {
        'courses': courses
    }
    return render(request, 'admissions/show_courses.html', context)

def manage_session(request):
    return render(request, 'admissions/manage_session.html')

def add_student(request):
    if request.method == 'POST':
        n = request.POST.get('name')
        e = request.POST.get('email')
        c = request.POST.get('contact')
        g = request.POST.get('gender')
        d = request.POST.get('dob')

        if User.objects.filter(username=e).exists():
            return redirect('add_student')

        # 1. Create the User and Profile
        user = User.objects.create_user(username=e, email=e, password='12234', first_name=n)
        StudentProfile.objects.create(user=user, phone_number=c)

        # 2. AUTOMATIC EMAIL LOGIC
        message = f"""
Dear {name},

🎉 Congratulations!

Your registration has been completed successfully on the Biotech Park Admission Portal.

You can now log in using the credentials below:

---------------------------------------
User ID / Email : {email}
Password        : {password}
---------------------------------------

Next Steps:
1. Login to the Admission Portal.
2. Complete your Basic Information.
3. Upload all required documents.
4. Wait for document verification by the Admin.
5. After verification, pay your admission fee.
6. Once the payment is successful, your course will be allotted.

Please keep this email safe for future login and admission-related communication.

If you have any questions or need assistance, please contact the Admission Office.

Regards,

Biotech Park Admission Team
"""
        return redirect('show_students')

    return render(request, 'admissions/add_student.html')

def show_students(request):
    # 1. Fetch all student profiles from the database
    profiles = StudentProfile.objects.all()

    # 2. Format the data into a list so it matches the {{ student.name }} tags in your HTML
    student_list = []
    for profile in profiles:
        student_list.append({
            'id': profile.id,
            'name': profile.user.first_name,
            'email': profile.user.email,
            'contact': profile.phone_number,
            'course': '-',           # Placeholder until we build the courses logic
            'doc_status': 'Pending'  # Placeholder until we build document verification
        })

    # 3. Send the list to the template
    context = {
        'students': student_list
    }
    return render(request, 'admissions/show_students.html', context)

def student_login(request):
    if request.method == 'POST':
        # 1. Get the data from the HTML form
        u = request.POST.get('username')
        p = request.POST.get('password')
        
        # 2. Check if the user exists in the database
        user = authenticate(request, username=u, password=p)
        
        if user is not None:
            # 3. Log the user in
            login(request, user)
            # 4. Redirect them to the dashboard page!
            return redirect('student_dashboard')
        else:
            # If the password or username is wrong, reload the page with an error
            messages.error(request, "Invalid username or password.")
            return redirect('student_login')
            
    return render(request, 'admissions/student_login.html')
    return render(request, 'admissions/student_login.html')

def student_dashboard(request):
    # We will pass dynamic student data here later, for now we render the template
    return render(request, 'admissions/student_dashboard.html')

def student_apply_now(request):
    return render(request, 'admissions/student_apply_now.html')

from django.shortcuts import render, redirect

def student_fees_payment(request):
    # Fetch the application/profile belonging to the logged-in user
    student = AdmissionApplication.objects.filter(user=request.user).first()
    
    context = {
        'student': student,
    }
    return render(request, 'admissions/student_fees_payment.html', context)

def student_enrolled_course(request):
    # Fetch the application/profile belonging to the logged-in user
    student = AdmissionApplication.objects.filter(user=request.user).first()
    
    context = {
        'student': student,
    }
    return render(request, 'admissions/student_enrolled_course.html', context)

def student_logout(request):
    # This safely clears the user's session
    logout(request)
    # Redirect them back to the login page you created earlier
    return redirect('student_login')

def verified_student(request):
    # Fetch verified students from database
    students = AdmissionApplication.objects.filter(status='Verified')
    context = {'students': students}
    return render(request, 'admissions/verified_student.html', context)
    
def pending_verification(request):
    # This will load the pending_verification.html file you copied earlier
    return render(request, 'admissions/pending_verification.html')


def process_dummy_payment(request):
    # Here you could update the database to say payment is complete!
    # For example: application.payment_status = 'Paid'
    # application.save()
    
    # After "processing", redirect to the success page
    return redirect('payment_success')


def payment_success(request):
    # Add the success message
    messages.success(request, 'Student registered successfully!')
    
    # Redirect back to the student dashboard
    return redirect('student_dashboard')

def dummy_payment_gateway(request):
    if request.method == 'POST':
        # When they submit their card/UPI details, send them to the OTP page
        return redirect('dummy_payment_otp')
    return render(request, 'admissions/dummy_payment_gateway.html')

def dummy_payment_otp(request):
    if request.method == 'POST':
        # When they submit the OTP, send them to the Success page
        return redirect('payment_success')
    return render(request, 'admissions/dummy_payment_otp.html')

def student_apply_step1(request):
    if request.method == 'POST':
        return redirect('student_apply_step2')
    return render(request, 'admissions/student_apply1.html')

def student_apply_step2(request):
    if request.method == 'POST':
        return redirect('student_fees_payment')
    return render(request, 'admissions/student_apply2.html')

from django.shortcuts import render
from .models import Session, Course, StudentProfile, AdmissionApplication

def admin_dashboard(request):
    total_sessions = Session.objects.count()
    total_courses = Course.objects.count()
    total_students = StudentProfile.objects.count()
    
    # Use 'status' instead of 'document_status'
    pending_verification = AdmissionApplication.objects.filter(status='Pending').count()
    verified_students = AdmissionApplication.objects.filter(status='Verified').count()
    enrolled_paid = AdmissionApplication.objects.filter(status='Paid').count()
    
    recent_activities = AdmissionApplication.objects.all().order_by('-id')[:5]

    context = {
        'total_sessions': total_sessions,
        'total_courses': total_courses,
        'total_students': total_students,
        'pending_verification': pending_verification,
        'verified_students': verified_students,
        'enrolled_paid': enrolled_paid,
        'recent_activities': recent_activities,
    }
    return render(request, 'admissions/admin_dashboard.html', context)

def enrolled_student(request):
    # This renders the enrolled students page for the admin dashboard
    # Later, you can pass actual database records here just like we did for the dashboard
    return render(request, 'admissions/enrolled_student.html')

def courses(request):
    return render(request, 'admissions/courses.html')

def about(request):
    return render(request, 'admissions/about.html')

def contact(request):
    return render(request, 'admissions/contact.html')


def admin_logout(request):
    logout(request)
    return redirect('custom_admin_login')

# --- DELETE COURSE VIEW ---
def delete_course(request, id):
    # Find the specific course by its ID
    course = get_object_or_404(Course, id=id) 
    # Delete it from the database
    course.delete() 
    # Refresh the page
    return redirect('show_courses') 


# --- EDIT COURSE VIEW ---
def edit_course(request, id):
    # Find the specific course by its ID
    course = get_object_or_404(Course, id=id)
    
    if request.method == "POST":
        # Your logic to save the updated data will go here
        pass
        
    context = {
        'course': course
    }
    # You will need to create this HTML file next to hold your edit form!
    return render(request, 'admissions/edit_course.html', context)

from .models import StudentProfile  # Using your actual model name from line 2

def admission_success(request, student_id):
    # Fetch the registered student profile from the database
    student = get_object_or_404(StudentProfile, id=student_id)
    
    context = {
        'student': student
    }
    return render(request, 'admissions/admission_success.html', context)
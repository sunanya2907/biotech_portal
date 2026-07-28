
# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class Session(models.Model):
    session_name = models.CharField(max_length=100)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.session_name

class Course(models.Model):
    session = models.ForeignKey(Session, on_delete=models.CASCADE)
    course_name = models.CharField(max_length=200)
    duration = models.CharField(max_length=50)
    fees = models.DecimalField(max_digits=10, decimal_places=2)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.course_name


class StudentProfile(models.Model):
    # Links to Django's built-in user (handles username, password, email)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15)
    address = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name} ({self.user.username})"


from django.db import models
from django.contrib.auth.models import User

# 1. Student Profile Model
class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return self.user.username

# 2. Admission Application Model
class AdmissionApplication(models.Model):
    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Verified', 'Verified'),
        ('Rejected', 'Rejected'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    
    # Step 1: Basic Information
    father_name = models.CharField(max_length=100)
    mother_name = models.CharField(max_length=100)
    full_address = models.TextField()
    
    # Step 2: Academic Details
    high_school_percentage = models.DecimalField(max_digits=5, decimal_places=2)
    intermediate_percentage = models.DecimalField(max_digits=5, decimal_places=2)
    
    # Step 3: Document Uploads
    aadhar_card = models.FileField(upload_to='documents/aadhar/')
    marksheet_10th = models.FileField(upload_to='documents/marksheets/')
    marksheet_12th = models.FileField(upload_to='documents/marksheets/')
    signature = models.ImageField(upload_to='documents/signatures/')
    
    # Admin Tracking
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    applied_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Application - {self.user.username}"

class AdmissionApplication(models.Model):
    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Verified', 'Verified'),
        ('Rejected', 'Rejected'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    
    # Step 1: Basic Information
    father_name = models.CharField(max_length=100)
    mother_name = models.CharField(max_length=100)
    full_address = models.TextField()
    
    # Step 2: Academic Details
    high_school_percentage = models.DecimalField(max_digits=5, decimal_places=2)
    intermediate_percentage = models.DecimalField(max_digits=5, decimal_places=2)
    
    # Step 3: Document Uploads
    aadhar_card = models.FileField(upload_to='documents/aadhar/')
    marksheet_10th = models.FileField(upload_to='documents/marksheets/')
    marksheet_12th = models.FileField(upload_to='documents/marksheets/')
    signature = models.ImageField(upload_to='documents/signatures/')
    
    # Admin Tracking
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    applied_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Application - {self.user.username}"


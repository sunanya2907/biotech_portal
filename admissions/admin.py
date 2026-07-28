from django.contrib import admin
from .models import StudentProfile, AdmissionApplication

admin.site.register(StudentProfile)
admin.site.register(AdmissionApplication)

from django.views.decorators.cache import cache_control

# 1. Place the decorator right here above the view function
@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def admin_dashboard(request):
    
    # 2. Your existing session check goes right inside the function
    if 'adminid' not in request.session:
        return redirect('adminlogin')
        
    return render(request, 'admissions/admin_dashboard.html')
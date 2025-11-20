from django.shortcuts import render, redirect
from django.contrib import messages

from Admincourses.forms import CourseForm
from authentication.models import UserProfile

from .models import Course
from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from .models import Course
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required

@login_required
def create_course(request):
    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            course = form.save(commit=False)
            course.created_by = request.user 
            course.save()
            messages.success(request, 'Course created successfully!')
            if request.user.username == 'Adminadmin' and request.user.check_password('admin123@'):
                return redirect('course_list')  # Redirect to the Admin teacher list
            
            # Check the user's role and redirect accordingly
            try:
                user_profile = request.user.userprofile  # Access the related UserProfile object

                if user_profile.user_type == 'teacher':
                    return redirect('Usercourse_list')  # Redirect to the Teacher's own list
                else:
                    messages.warning(request, "Unrecognized user type. Redirecting to the default course list.")
                    return redirect('course_list')  # Fallback redirect
            except UserProfile.DoesNotExist:
                # Handle the case where a UserProfile does not exist for the user
                messages.error(request, "User profile does not exist.")
                return redirect('login') 
    else:
        form = CourseForm()

    return render(request, 'Admincourses/course_create.html', {'form': form})

def course_list(request):
    query = request.GET.get('query', '')
    if query:
        courses = Course.objects.filter(
            title__icontains=query
        )
    else:
        courses = Course.objects.all()
    
    return render(request, 'Admincourses/course_read.html', {'courses': courses})



@login_required
def delete_course(request, id):
    course = get_object_or_404(Course, id=id)
    course.delete()
    messages.success(request,f'Course "{course.title}" deleted successfully!')
    try:
        user_profile = request.user.userprofile  # Access the related UserProfile object

        if request.user.username == 'Adminadmin' and request.user.check_password('admin123@'):
            return redirect('course_list')  # Redirect to the Admin teacher list

        if user_profile.user_type == 'teacher':
            return redirect('user_submitted_courses')  # Redirect to the Teacher's own list
        else:
            messages.warning(request, "Unrecognized user type. Redirecting to the default teacher list.")
            return redirect('course_list')  # Fallback redirect
    except UserProfile.DoesNotExist:
        # Handle the case where a UserProfile does not exist for the user
        # messages.error(request, "User profile does not exist.")
        return redirect('login')




def edit_course(request, id):
    course = get_object_or_404(Course, id=id)
    if request.method == 'POST':
        course.title = request.POST.get('title')
        
        # Handle image file
        if 'image' in request.FILES:
            course.image = request.FILES['image']
        
        course.save()

        if request.user.username == 'Adminadmin' and request.user.check_password('admin123@'):
                return redirect('course_list')  # Redirect to the Admin teacher list

            # Check the user's role and redirect accordingly
        try:
            user_profile = request.user.userprofile  # Access the related UserProfile object
            if user_profile.user_type == 'teacher':
                    return redirect('user_submitted_courses')  # Redirect to the Teacher's own list
            else:
                messages.warning(request, "Unrecognized user type. Redirecting to the default teacher list.")
                return redirect('course_list')  # Fallback redirect
        except UserProfile.DoesNotExist:
                # Handle the case where a UserProfile does not exist for the user
                messages.error(request, "User profile does not exist.")
                return redirect('login')   
    return render(request, 'Admincourses/course_update.html', {'course': course})

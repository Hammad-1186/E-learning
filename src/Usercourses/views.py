from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404


from Admincourses.models import Course
from django.contrib import messages

# Create your views here.
def Usercourse_list(request):
    query = request.GET.get('query', '')
    if query:
        courses = Course.objects.filter(
            title__icontains=query
        )
    else:
        courses = Course.objects.all()
    
    return render(request, 'Usercourses/read_courses.html', {'courses': courses})


@login_required
def user_submitted_courses(request):
    query = request.GET.get('query', '')
    
    # Filter courses by the currently logged-in user
    if query:
        courses = Course.objects.filter(
            created_by=request.user,
            name__icontains=query
        )
    else:
        courses = Course.objects.filter(created_by=request.user)
    
    return render(request, 'Usercourses/user_submitted_courses.html', {'courses': courses})



def Studentcourse_list(request):
    query = request.GET.get('query', '')
    if query:
        courses = Course.objects.filter(
            title__icontains=query
        )
    else:
        courses = Course.objects.all()
    
    return render(request, 'Usercourses/read_studentcourses.html', {'courses': courses})




@login_required
def register_course(request, course_id):
    user_profile = request.user.userprofile

    # Ensure only students can register for courses
    if user_profile.user_type != 'student':
        messages.error(request, "Only students can register for courses.")
        return redirect('Studentcourse_list')

    # Get the course object
    course = get_object_or_404(Course, id=course_id)

    # Add the course to the student's registered courses
    user_profile.registered_courses.add(course)
    messages.success(request, f"You have successfully registered for {course.title}.")

    return redirect('registered_courses')  # Redirect to the registered courses page


@login_required
def registered_courses(request):
    # Ensure only students can view their registered courses
    user_profile = request.user.userprofile
    if user_profile.user_type != 'student':
        messages.error(request, "Only students can view registered courses.")
        return redirect('Studentcourse_list')

    return render(request, 'Usercourses/registered_courses.html')


@login_required
def delete_registered_course(request, course_id):
    # Ensure only students can delete their registered courses
    user_profile = request.user.userprofile
    if user_profile.user_type != 'student':
        messages.error(request, "Only students can delete their registered courses.")
        return redirect('registered_courses')

    # Get the course and delete it
    course_to_delete = get_object_or_404(user_profile.registered_courses, id=course_id)
    user_profile.registered_courses.remove(course_to_delete)
    messages.success(request, "Course successfully deleted.")
    return redirect('registered_courses')
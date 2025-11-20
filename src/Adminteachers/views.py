from pyexpat.errors import messages
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render, redirect

from authentication.models import UserProfile
from .forms import TeachersForm
from .models import Teachers  # Import the Teacher model
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required

#*******************************************************************************************

from django.shortcuts import render

@login_required
def add_teacher(request):
    if request.method == 'POST':
        form = TeachersForm(request.POST, request.FILES)
        if form.is_valid():
            teacher = form.save(commit=False)
            teacher.created_by = request.user 
            teacher.save()
            # Check for the specific admin username and password
            if request.user.username == 'Adminadmin' and request.user.check_password('admin123@'):
                return redirect('teacher_list')  # Redirect to the Admin teacher list
            
            # Check the user's role and redirect accordingly
            try:
                user_profile = request.user.userprofile  # Access the related UserProfile object

                if user_profile.user_type == 'teacher':
                    return redirect('Userteacher_list')  # Redirect to the Teacher's own list
                else:
                    messages.warning(request, "Unrecognized user type. Redirecting to the default teacher list.")
                    return redirect('teacher_list')  # Fallback redirect
            except UserProfile.DoesNotExist:
                # Handle the case where a UserProfile does not exist for the user
                messages.error(request, "User profile does not exist.")
                return redirect('login')  # Redirect to login or another appropriate page
    else:
        form = TeachersForm()

    # Render the add_teacher form
    return render(request, 'Adminteachers/add_teacher.html', {'form': form})


def teacher_list(request):
    query = request.GET.get('query', '')
    if query:
        teachers = Teachers.objects.filter(
            specialization__icontains=query
        )
    else:
        teachers = Teachers.objects.all()
    
    return render(request, 'Adminteachers/read_teacher.html', {'teachers': teachers})



@login_required
def delete_teacher(request, id):
    teacher = get_object_or_404(Teachers, id=id)
    teacher.delete()
    
    # Check the user's role and redirect accordingly
    try:
        user_profile = request.user.userprofile  # Access the related UserProfile object

        if request.user.username == 'Adminadmin' and request.user.check_password('admin123@'):
            return redirect('teacher_list')  # Redirect to the Admin teacher list

        if user_profile.user_type == 'teacher':
            return redirect('user_submitted_teachers')  # Redirect to the Teacher's own list
        else:
            messages.warning(request, "Unrecognized user type. Redirecting to the default teacher list.")
            return redirect('teacher_list')  # Fallback redirect
    except UserProfile.DoesNotExist:
        messages.error(request, "User profile does not exist.")
        return redirect('login')


def edit_teacher(request, id):
    teacher = get_object_or_404(Teachers, id=id)
    if request.method == 'POST':
        teacher.name = request.POST.get('name')
        teacher.specialization = request.POST.get('specialization')
        teacher.qualification = request.POST.get('qualification')
        teacher.facebook_name = request.POST.get('facebook_name')
        teacher.facebook_link = request.POST.get('facebook_link')
        teacher.twitter_name = request.POST.get('twitter_name')
        teacher.twitter_link = request.POST.get('twitter_link')
        teacher.linkedin_name = request.POST.get('linkedin_name')
        teacher.linkedin_link = request.POST.get('linkedin_link')
        teacher.instagram_name = request.POST.get('instagram_name')
        teacher.instagram_link = request.POST.get('instagram_link')
        teacher.youtube_name = request.POST.get('youtube_name')
        teacher.youtube_link = request.POST.get('youtube_link')

        # Handle image file
        if 'image' in request.FILES:
            teacher.image = request.FILES['image']
        
        teacher.save()
        if request.user.username == 'Adminadmin' and request.user.check_password('admin123@'):
                return redirect('teacher_list')  # Redirect to the Admin teacher list

            # Check the user's role and redirect accordingly
        try:
            user_profile = request.user.userprofile  # Access the related UserProfile object
            if user_profile.user_type == 'teacher':
                    return redirect('user_submitted_teachers')  # Redirect to the Teacher's own list
            else:
                messages.warning(request, "Unrecognized user type. Redirecting to the default teacher list.")
                return redirect('teacher_list')  # Fallback redirect
        except UserProfile.DoesNotExist:
                # Handle the case where a UserProfile does not exist for the user
                messages.error(request, "User profile does not exist.")
                return redirect('login')   
        

    return render(request, 'Adminteachers/edit_teacher.html', {'teacher': teacher})





#*******************************************************************************************************************************************************************************************




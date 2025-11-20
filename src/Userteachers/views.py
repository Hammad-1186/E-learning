from django.http import HttpResponse
from django.shortcuts import render
from django.core.mail import EmailMessage
from django.shortcuts import get_object_or_404, redirect

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from Adminteachers.models import Teachers
from authentication.models import UserProfile

# Create your views here.
def Userteacher_list(request):
    query = request.GET.get('query', '')
    if query:
        teachers = Teachers.objects.filter(
            specialization__icontains=query
        )
    else:
        teachers = Teachers.objects.all()
    
    return render(request, 'Userteachers/read_teacher.html', {'teachers': teachers})


@login_required
def user_submitted_teachers(request):
    query = request.GET.get('query', '')
    
    # Filter teachers by the currently logged-in user
    if query:
        teachers = Teachers.objects.filter(
            created_by=request.user,
            specialization__icontains=query
        )
    else:
        teachers = Teachers.objects.filter(created_by=request.user)
    
    return render(request, 'Userteachers/user_submitted_teacher.html', {'teachers': teachers})


def Studentteacher_list(request):
    query = request.GET.get('query', '')
    if query:
        teachers = Teachers.objects.filter(
            specialization__icontains=query
        )
    else:
        teachers = Teachers.objects.all()
    
    return render(request, 'Userteachers/read_Studentteacher.html', {'teachers': teachers})

@login_required
def send_email_to_teacher(request, teacher_id):
    if request.user.userprofile.user_type != 'student':
        return HttpResponse("Unauthorized", status=401)

    teacher = get_object_or_404(Teachers, id=teacher_id)
    student_profile = get_object_or_404(UserProfile, user=request.user)
    
    # Use teacher's specialization as the subject
    subject = f"Request for {teacher.specialization} Class"
    
    # Define the email body, including the sender's email address
    body = f"""
    Hi {teacher.name},

    A student ( {student_profile.user.username} ) from the e-learning platform has requested you to take a class of {teacher.specialization}.
    You can reply them at {request.user.email}.

    They look forward to your response.

    Thanks,
    {student_profile.user.username}

    Online E-Learning Platform
    """
    
    email = EmailMessage(
        subject=subject,
        body=body,
        from_email=request.user.email,  # Sender's email
        to=[teacher.email]  
    )
    email.send()
    messages.success(request, f"Email successfully sent to {teacher.name}.")

    return redirect('Studentteacher_list')  
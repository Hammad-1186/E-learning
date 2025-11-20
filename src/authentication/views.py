from django.contrib.auth import views as auth_views,logout,login
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from authentication.models import UserProfile
from .forms import CustomUserCreationForm
from django.contrib.auth import update_session_auth_hash
from .forms import CustomPasswordChangeForm
from django.contrib.auth.models import User
from django.core.mail import send_mail  # Django's function to send emails
from django.conf import settings  # To access the email settings
from django.template.loader import render_to_string  # To render HTML template to string
from django.utils.html import strip_tags  # To convert HTML to plain text





def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save(commit=True)  # Save the user instance and create UserProfile
            
            auth_login(request, user)
            send_registration_email(user)  # Send the registration email

            messages.success(request, 'Signup successful! You are now logged in.')
            return redirect('signup') 
    else:
        form = CustomUserCreationForm()

    return render(request, 'registration/signup.html', {'form': form})


class MyPasswordResetView(auth_views.PasswordResetView):
    template_name = 'registration/password_reset_form.html'





def send_registration_email(user):
    # Prepare the subject, message, and recipient details
    subject = 'Welcome to the E-Learning Website'  # Email subject line
    
    # Use an HTML template for the email content
    html_message = render_to_string('email_templates/registration_email.html', {'user': user})
    
    # Convert the HTML message to plain text for clients that don’t support HTML
    plain_message = strip_tags(html_message)
    
    from_email = f"E-Learning Platform <{settings.DEFAULT_FROM_EMAIL}>"  # Custom sender name
    to_email = user.email  # The user's email (obtained from the user object)

    # Send the email using Django's send_mail function
    send_mail(
        subject,  # Subject of the email
        plain_message,  # Plain-text message (for clients that don’t support HTML)
        from_email,  # Sender email (configured in settings.py)
        [to_email],  # List of recipient emails (here, the user's email)
        html_message=html_message  # HTML message (optional, but recommended)
    )



def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('index')
        else:
            form = CustomUserCreationForm()
            return render(request, 'registration/login.html', {'form': form, 'error': 'Invalid username or password.'})
    return render(request, 'registration/login.html')


@login_required(login_url='login')  # Redirect to the login page if the user is not logged in
def index_view(request):
    if request.user.username == 'Adminadmin' and request.user.check_password('admin123@'):
        return redirect('admin_index')  # Redirect to the admin index page

    try:
        user_profile = request.user.userprofile  # Access the related UserProfile object

        if user_profile.user_type == 'teacher':
            return render(request, 'index.html')  # Render the teacher's index page
        elif user_profile.user_type == 'student':
            return render(request, 'Student_index.html')  # Render the student's index page
        else:
            return render(request, 'index.html')  # Fallback if user_type is not found
    except UserProfile.DoesNotExist:
        # Handle the case where a UserProfile does not exist for the user
        messages.error(request, "User profile does not exist.")
        return redirect('login')  # Redirect to login or another appropriate page

def index(request):
    if request.user.is_authenticated:
        return index_view(request)  # If the user is authenticated, render the index.html page
    return render(request, 'wlindex.html')  # If not authenticated, render the wlindex.html page

@login_required
def change_password(request):
    if request.method == 'POST':
        form = CustomPasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)  # Prevent logout
            return redirect('index')  # Redirect to index page
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CustomPasswordChangeForm(user=request.user)
    
    return render(request, 'registration/change_password.html', {'form': form})



def admin_login(request):
    error_message = None

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Hardcoded credentials
        correct_username = "Adminadmin"
        correct_password = "admin123@"

        # Check credentials
        if username == correct_username and password == correct_password:
            # Authenticate the admin user (this doesn't create a Django user session)
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)  # This logs in the user if the user object exists (Django session)
                return redirect('admin_index')
            else:
                # Manually log in the admin without Django's user management (using sessions)
                request.session['admin_logged_in'] = True
                request.session['admin_username'] = username
                return redirect('admin_index')
        elif username != correct_username and password != correct_password:
            error_message = "Incorrect username and password."
        elif username != correct_username:
            error_message = "Incorrect username."
        elif password != correct_password:
            error_message = "Incorrect password."

    return render(request, 'registration/admin_login.html', {'error_message': error_message})

def admin_index(request):
    # Check if the admin is logged in either via Django's user management or manual session
    if request.user.is_authenticated or request.session.get('admin_logged_in'):
        return render(request, 'admin_index.html', {'username': request.session.get('admin_username', 'Admin')})
    else:
        return redirect('admin_login')

def admin_logout(request):
    # Clear the session data to log the admin out
    request.session.flush()
    logout(request)  # This logs out a Django authenticated user
    return redirect('index')





@login_required
def edit_profile(request):
    user = request.user
    user_profile = user.userprofile

    if request.method == "POST":
        username = request.POST.get("username")
        profile_image = request.FILES.get("profile_image")

        # Update username if changed
        if username and username != user.username:
            user.username = username
            user.save()

        # Update profile image if changed
        if profile_image:
            user_profile.profile_image = profile_image
            user_profile.save()

        # Redirect based on user type
        if user.userprofile.user_type == 'admin':
            return redirect('admin_index')  # Redirect to the admin index page
        else:
            return redirect('index')  # Redirect to the regular index page

    return render(request, "registration/edit_profile.html", {"user": user})



# def user_list(request):
#     # Fetch all users from the User model
#     users = User.objects.all()

#     # Fetch related user profiles to get additional information like user type
#     profiles = UserProfile.objects.filter(user__in=users)

#     # Pass both users and profiles to the template
#     context = {
#         'users': users,
#         'profiles': profiles,
#     }
#     return render(request, 'registration/users_detail.html', context)



def user_list(request):
    # Fetch all student profiles from UserProfile model
    student_profiles = UserProfile.objects.filter(user_type='student')

    # Fetch the corresponding User objects for these profiles
    users = User.objects.filter(userprofile__in=student_profiles)

    # Pass both users and profiles to the template
    context = {
        'users': users,
        'profiles': student_profiles,
    }
    return render(request, 'registration/users_detail.html', context)




from django.shortcuts import render, redirect
from django.contrib import messages
from .models import User
from .forms import SignupForm, LoginForm, EditProfileForm
from django.conf import settings
import os

# Signup
def signup(request):
    form = SignupForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        data = form.cleaned_data
        if User.objects(username=data['username']).first():
            messages.error(request, "Username already exists.")
        else:
            user = User(
                name=data['name'],
                username=data['username'],
                email=data['email'],
                password=data['password']
            )
            user.save()
            request.session['username'] = user.username
            request.session['profile_photo'] = user.profilephoto
            return redirect('home')
    return render(request, 'users/signup.html', {'form': form})

# Login
def login_view(request):
    form = LoginForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        data = form.cleaned_data
        user = User.objects(username=data['username'], password=data['password']).first()
        if user:
            request.session['username'] = user.username
            request.session['profile_photo'] = user.profilephoto
            return redirect('home')
        else:
            form.add_error(None, "Invalid username or password.")
    return render(request, 'users/login.html', {'form': form})

# Logout
def logout_view(request):
    request.session.flush()
    return redirect('login')

# Profile
def profile(request):
    if 'username' not in request.session:
        return redirect('login')
    user = User.objects(username=request.session['username']).first()
    return render(request, 'users/profile.html', {'user': user})

# Edit Profile
def edit_profile(request):
    if 'username' not in request.session:
        return redirect('login')
    user = User.objects(username=request.session['username']).first()
    form = EditProfileForm(request.POST or None, request.FILES or None, initial={
        'name': user.name,
        'discord_id': user.discord_id,
        'mobile': user.mobile
    })
    if request.method == 'POST' and form.is_valid():
        data = form.cleaned_data
        user.name = data['name']
        user.discord_id = data['discord_id']
        user.mobile = data['mobile']
        if request.FILES.get('profilephoto'):
            profile_img = request.FILES['profilephoto']
            filepath = os.path.join(settings.MEDIA_ROOT, profile_img.name)
            with open(filepath, 'wb') as f:
                for chunk in profile_img.chunks():
                    f.write(chunk)
            user.profilephoto = f'/media/{profile_img.name}'
            request.session['profile_photo'] = user.profilephoto
        user.save()
        return redirect('profile')
    return render(request, 'users/editProfile.html', {'form': form, 'user': user})

# Delete Account
def delete_account(request):
    if 'username' not in request.session:
        return redirect('login')
    user = User.objects(username=request.session['username']).first()
    user.delete()
    request.session.flush()
    return redirect('signup')

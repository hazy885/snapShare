from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout, authenticate, login
from django.contrib import messages
from django.http import HttpResponseForbidden
from .models import Post
from .forms import PostForm, CustomUserCreationForm, CustomAuthenticationForm

@login_required
def home(request):
    posts = Post.objects.all()
    return render(request, "home.html", {'posts': posts })


@login_required
def create_post(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            Post = form.save(commit=False)
            Post.user = request.user
            Post.save()
            messages.success(request, "Post created successfully!")
            return redirect('base:home')
    else:
        form = PostForm()
        
    return render(request, "create_post.html", {'form': form})

def authView(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST or None)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! Please log in.")
            return redirect('base:login')
    else:
      form = CustomUserCreationForm()
    return render(request, "registration/signUp.html", {"form": form})

@login_required
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    if post.user != request.user:
        return HttpResponseForbidden("You can only delete your own posts.")
    
    if request.method == "POST":
        post.delete()
        messages.success(request, "Post deleted successfully!")
        return redirect('base:home')
    
    return render(request, "delete_post.html", {'post': post})

def custom_login(request):
    if request.user.is_authenticated:
        return redirect('base:home')
    
    if request.method == "POST":
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('base:home')
    else:
        form = CustomAuthenticationForm()
    
    return render(request, "registration/login.html", {"form": form})

def custom_logout(request):
    logout(request)
    return redirect('base:login')

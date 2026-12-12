from django.contrib.auth.models import Group
from .forms import CustomUserCreationForm
from django.core.exceptions import PermissionDenied
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from rest_framework import generics
from .models import InternshipRequest
from .serializers import InternshipRequestSerializer

class InternshipRequestListCreateView(generics.ListCreateAPIView):
    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer

    def get_queryset(self):
        queryset = InternshipRequest.objects.all()
        status_param = self.request.query_params.get('status')
        if status_param:
            queryset = queryset.filter(status=status_param.upper())
        return queryset

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)

class InternshipRequestDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer



def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})


def user_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')


@login_required
def dashboard(request):
    user = request.user
    group_names = set(user.groups.values_list('name', flat=True))

    if user.is_superuser or 'Admin' in group_names:
        role = 'Admin'
    elif 'Lecturer' in group_names:
        role = 'Lecturer'
    elif 'Student' in group_names:
        role = 'Student'
    else:
        role = None

    return render(request, 'accounts/dashboard.html', {'user': user, 'role': role})
@login_required
def lecturer_dashboard(request):
    if not (request.user.groups.filter(name='Lecturer').exists() or request.user.is_superuser):
        raise PermissionDenied
    return render(request, 'accounts/lecturer_dashboard.html')
@login_required
def profile(request):
    groups = request.user.groups.values_list('name', flat=True)
    if groups:
        role = ", ".join(groups)
    elif request.user.is_superuser:
        role = "Superuser"
    else:
        role = "No role assigned"
    return render(request, 'accounts/profile.html', {'role': role})
def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            student_group, _ = Group.objects.get_or_create(name='Student')
            user.groups.add(student_group)
            messages.success(request, "Account created. Please log in.")
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})
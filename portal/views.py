from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import Workshop, Profile, WorkshopProposal
from .forms import SignupForm, WorkshopForm, ProposalForm, ProfilePhotoForm


def home(request):
    upcoming = Workshop.objects.filter(
        session_date__gte=timezone.now()
    ).order_by('session_date')[:3]

    featured = Workshop.objects.filter(
        session_date__gte=timezone.now()
    ).order_by('session_date').first()

    total_workshops = Workshop.objects.count()

    return render(request, 'portal/home.html', {
        'workshops': upcoming,
        'featured': featured,
        'total_workshops': total_workshops,
    })


def workshop_list(request):
    records = Workshop.objects.select_related(
        'created_by'
    ).order_by('session_date')

    paginator = Paginator(records, 5)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'portal/workshop_list.html', {
        'page_obj': page_obj,
        'total_workshops': paginator.count,
    })


def workshop_detail(request, pk):
    workshop = get_object_or_404(Workshop, pk=pk)
    return render(request, 'portal/workshop_detail.html', {'workshop': workshop})

@login_required
def workshop_create(request):
    form = WorkshopForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        workshop = form.save(commit=False)
        workshop.created_by = request.user
        workshop.save()
        messages.success(request, 'Workshop created successfully.')
        return redirect('workshop_detail', pk=workshop.pk)
    return render(request, 'portal/workshop_form.html', {'form': form, 'heading': 'Create workshop'})

@login_required
def workshop_update(request, pk):
    workshop = get_object_or_404(Workshop, pk=pk)
    if not (request.user.is_staff or workshop.created_by == request.user):
        messages.error(request, 'You do not have permission to edit this record.')
        return redirect('workshop_detail', pk=pk)
    form = WorkshopForm(request.POST or None, instance=workshop)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Workshop updated successfully.')
        return redirect('workshop_detail', pk=pk)
    return render(request, 'portal/workshop_form.html', {'form': form, 'heading': 'Edit workshop'})

@login_required
def workshop_delete(request, pk):
    workshop = get_object_or_404(Workshop, pk=pk)
    if not (request.user.is_staff or workshop.created_by == request.user):
        messages.error(request, 'You do not have permission to delete this record.')
        return redirect('workshop_detail', pk=pk)
    if request.method == 'POST':
        workshop.delete()
        messages.success(request, 'Workshop deleted.')
        return redirect('workshop_list')
    return render(request, 'portal/workshop_confirm_delete.html', {'workshop': workshop})

def signup(request):
    form = SignupForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        Profile.objects.create(user=user, photo=form.cleaned_data.get('photo'))
        login(request, user)
        messages.success(request, 'Registration successful. Welcome!')
        return redirect('workshop_list')
    return render(request, 'portal/signup.html', {'form': form})

def login_view(request):
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        messages.success(request, 'Login successful.')
        return redirect('workshop_list')
    return render(request, 'portal/login.html', {'form': form})

def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.info(request, 'You have logged out.')
    return redirect('home')

@login_required
def profile(request):
    profile_obj, _ = Profile.objects.get_or_create(user=request.user)
    form = ProfilePhotoForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        new_photo = form.cleaned_data.get('photo')
        if new_photo:
            profile_obj.photo = new_photo
            profile_obj.save()
            messages.success(request, 'Profile picture updated.')
        return redirect('profile')
    return render(request, 'portal/profile.html', {'profile': profile_obj, 'form': form})

@login_required
def proposal_create(request):
    form = ProposalForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        proposal = form.save(commit=False)
        proposal.submitted_by = request.user
        proposal.save()
        messages.success(request, 'Proposal submitted successfully for review.')
        return redirect('workshop_list')
    return render(request, 'portal/proposal_form.html', {'form': form})

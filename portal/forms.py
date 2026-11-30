from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.utils import timezone
from .models import Workshop, WorkshopProposal

class SignupForm(UserCreationForm):
    email = forms.EmailField(required=True)
    photo = forms.ImageField(required=False, help_text='JPG, PNG, or WEBP; maximum 2 MB.')
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')
    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('This email address is already registered.')
        return email
    def clean_photo(self):
        photo = self.cleaned_data.get('photo')
        if photo:
            ext = photo.name.rsplit('.', 1)[-1].lower()
            if ext not in ('jpg', 'jpeg', 'png', 'webp'):
                raise forms.ValidationError('Only JPG, JPEG, PNG, and WEBP images are allowed.')
            if photo.size > 2 * 1024 * 1024:
                raise forms.ValidationError('Image size must not exceed 2 MB.')
        return photo

class ProfilePhotoForm(forms.Form):
    photo = forms.ImageField(required=False)
    def clean_photo(self):
        photo = self.cleaned_data.get('photo')
        if photo:
            ext = photo.name.rsplit('.', 1)[-1].lower()
            if ext not in ('jpg', 'jpeg', 'png', 'webp'):
                raise forms.ValidationError('Only JPG, JPEG, PNG, and WEBP images are allowed.')
            if photo.size > 2 * 1024 * 1024:
                raise forms.ValidationError('Image size must not exceed 2 MB.')
        return photo

class WorkshopForm(forms.ModelForm):
    class Meta:
        model = Workshop
        fields = ('title', 'speaker_name', 'session_date', 'end_date', 'venue', 'seat_limit', 'description')
        widgets = {
            'session_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'end_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'description': forms.Textarea(attrs={'rows': 4}),
        }
    def clean(self):
        data = super().clean()
        start = data.get('session_date')
        end = data.get('end_date')
        capacity = data.get('seat_limit')
        if start and end and end <= start:
            raise forms.ValidationError('Workshop end date/time must be after its start.')
        if start and start < timezone.now():
            raise forms.ValidationError('Workshop start must be a future date/time.')
        if capacity is not None and capacity < 1:
            self.add_error('seat_limit', 'Seat capacity must be a positive number.')
        return data

class ProposalForm(forms.ModelForm):
    class Meta:
        model = WorkshopProposal
        fields = ('title', 'speaker_name', 'proposed_date', 'venue', 'seat_limit', 'description')
        widgets = {'proposed_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
                   'description': forms.Textarea(attrs={'rows': 4})}
    def clean_proposed_date(self):
        date = self.cleaned_data['proposed_date']
        if date < timezone.now():
            raise forms.ValidationError('Proposal date must be in the future.')
        return date
    def clean_seat_limit(self):
        capacity = self.cleaned_data['seat_limit']
        if capacity < 1:
            raise forms.ValidationError('Seat capacity must be greater than zero.')
        return capacity

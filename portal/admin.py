from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from .models import Profile, Workshop, WorkshopProposal

# Display registered users and their login information
admin.site.unregister(User)

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = (
        'username',
        'email',
        'first_name',
        'last_name',
        'last_login',
        'date_joined',
        'is_staff'
    )

# Profile management
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user',)

# Workshop management
@admin.register(Workshop)
class WorkshopAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'speaker_name',
        'session_date',
        'venue',
        'seat_limit',
        'created_by'
    )
    list_filter = ('session_date', 'venue')
    search_fields = ('title', 'speaker_name', 'venue')

# Workshop proposal management
@admin.register(WorkshopProposal)
class WorkshopProposalAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'speaker_name',
        'proposed_date',
        'submitted_by',
        'submitted_at'
    )
    search_fields = ('title', 'speaker_name')

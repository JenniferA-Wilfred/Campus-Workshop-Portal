from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('workshops/', views.workshop_list, name='workshop_list'),
    path('workshops/<int:pk>/', views.workshop_detail, name='workshop_detail'),
    path('workshops/create/', views.workshop_create, name='workshop_create'),
    path('workshops/<int:pk>/edit/', views.workshop_update, name='workshop_update'),
    path('workshops/<int:pk>/delete/', views.workshop_delete, name='workshop_delete'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('proposals/new/', views.proposal_create, name='proposal_create'),
]

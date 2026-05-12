from django.urls import path
from .views import *
urlpatterns = [
    path('',loginPage,name='login'),
    path('logout/',logoutPage,name='logout'),
    path('register/',registerPage,name='register'),
    path('dashboard/',dashboardPage,name='dashboard'),
    path('recruiterprofile/',recruiterProfilePage,name='recruiterprofile'),
    path('jobseeker/',jobSeekerProfilePage,name='jobseeker'),


    path('jobpost/',jobPostPage,name='jobpost'),
    path('viewjobs/<int:id>/',viewJobsPage,name='viewjobs'),
    path('deleteJob/<int:id>/',deleteJobPage,name='deleteJob'),
    path('editJob/<int:id>/',editJobPage,name='editJob'),
    path('applyJob/<int:id>/',applyJobPage,name='applyJob'),

    
    path('applications/',seekerApplicationsPage,name='applications'),
    path('showSeeker/<int:id>/',showJobApplicationsPage,name='showSeeker'),
    
]
from django.shortcuts import render,redirect,get_object_or_404
from .models import *
from .forms import*
from django.contrib.auth import login,logout
from django.contrib import messages
from django.db.models import Q
from django.contrib.auth.decorators import login_required

def registerPage(request):
    if request.method == 'POST':
        form = CustomUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = CustomUserForm()
    
    context ={
        'form' : form,
        'form_title' : 'Registration Form',
        'btn' : 'Register'
    }

    return render(request, 'base/auth_baseForm.html', context)


def loginPage(request):
    if request.method == 'POST':
        form =AuthForm(request, request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)

            return redirect('dashboard')
    
    form =AuthForm()
    context ={
        'form' : form,
        'form_title' : 'Login Form',
        'btn' : 'Login'

    }

    return render(request, 'base/auth_baseForm.html', context)

def logoutPage(request):
    logout(request)
    return redirect('login')


def dashboardPage(request):

    data = JobPostModel.objects.all()
    context = {
        'job_post':data
    }

    return render(request,'dashboard.html',context)


@login_required
def recruiterProfilePage(request):

    try:
        user = RecruiterProfileModel.objects.get(user = request.user)
    except RecruiterProfileModel.DoesNotExist:
        user = RecruiterProfileModel.objects.create(user = request.user)

    if request.method =='POST':
        form = RecruiterProfileForm(request.POST, request.FILES, instance=user)

        if form.is_valid():
            form.save()
            return redirect('recruiterprofile')

    form = RecruiterProfileForm(instance=user)
    context={
        'form':form,
        'form_title': 'Recruiter Profile',
        'btn': 'Update',
        'user': user,

    }

    return render(request,'base/baseForm.html',context)

@login_required
def jobSeekerProfilePage(request):

    try:
        user = JobSeekerProfileModel.objects.get(user = request.user)
    except JobSeekerProfileModel.DoesNotExist:
        user = JobSeekerProfileModel.objects.create(user = request.user)

    if request.method =='POST':
        form = SeekerForm(request.POST, request.FILES, instance=user)

        if form.is_valid():
            form.save()
            return redirect('jobseeker')

    form = SeekerForm(instance=user)
    context={
        'form':form,
        'form_title': 'Seeker Profile',
        'btn': 'Update',
        'user': user,
    }

    return render(request,'base/baseForm.html',context)



@login_required
def jobPostPage(request):
    if request.user.user_type == 'Recruiter':
        if request.method == 'POST':

            form = JobPostForm(request.POST)
            if form.is_valid():
                data = form.save(commit = False)
                data.user = request.user
                data.save()
                return redirect('dashboard')

    form = JobPostForm()
    context = {
        'form' :form,
        'form_title': 'Post A New Job',
        'btn': 'Job Post',
        
    }
    return render(request, 'base/baseForm.html', context)

def viewJobsPage(request,id):
    job = get_object_or_404(JobPostModel, id=id)
    context ={
        'job':job
    }
    return render(request, 'viewJob.html',context)



@login_required
def editJobPage(request,id):

    get_job = get_object_or_404(JobPostModel, id=id, user=request.user)
    if request.user.user_type == 'Recruiter':
        if request.method == 'POST':
            form = JobPostForm(request.POST, instance=get_job)
            if form.is_valid():
                data = form.save(commit = False)
                data.user = request.user
                data.save()
                return redirect('dashboard')
            
    form = JobPostForm(instance=get_job)
    context = {
        'form' :form,
        'form_title': 'Edit this Job',
        'btn': 'Edit',
        
    }
    return render(request, 'base/baseForm.html', context)

@login_required
def deleteJobPage(request,id):
    get_object_or_404(JobPostModel, id=id, user=request.user).delete()
    return redirect('dashboard')

@login_required
def applyJobPage(request,id):

    user, _ = JobSeekerProfileModel.objects.get_or_create(user=request.user)
    job = get_object_or_404(JobPostModel, id=id)

    ApplyJobModel.objects.create(
        job_seeker = user,
        job = job,
        status ='Pending'
    )
    messages.success(request,"Applied Successfully")
    return redirect('dashboard')

@login_required
def seekerApplicationsPage(request):
    seeker, _ = JobSeekerProfileModel.objects.get_or_create(user=request.user)

    data = ApplyJobModel.objects.filter(job_seeker =seeker)

    context={
        'jobs':data
    }
    return render(request,'my_applications.html',context)

@login_required
def showJobApplicationsPage(request,id):

    job_post_id = get_object_or_404(JobPostModel, id=id, user=request.user)
    filter_applications = ApplyJobModel.objects.filter(job=job_post_id)

    context={
        'data':filter_applications
    }
    return render(request,'applicants.html', context)


def update_status(request, status):
    # 1. Fetch the application
    application = get_object_or_404(ApplyJobModel, id)
    
    # 2. Security Check: Compare the logged-in User to the User linked to the Recruiter profile
    if request.user != application.job.user.user:
        messages.error(request, "You do not have permission to change this status.")
        return redirect('dashboard')
    
    # 3. Update and Save
    application.status = status
    application.save()
    
    # 4. Message and Redirect
    messages.success(request, f"Application status updated to {status}!")
    return redirect('applicants', id=application.job.id)


def deleteApplyage(req,id):
    data = get_object_or_404(ApplyJobModel,id=id)
    data.delete()
    return redirect('applyview')


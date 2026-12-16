from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUserModel(AbstractUser):
    USER_TYPE = [
        ('Recruiter', 'Recruiter'),
        ('JobSeeker', 'JobSeeker'),
    ]

    user_type = models.CharField(choices=USER_TYPE, max_length=50, null=True)
    display_name = models.CharField(max_length=100, null=True)

    def __str__(self):
        return self.username
    

class RecruiterProfileModel(models.Model):
    user = models.OneToOneField(CustomUserModel, on_delete=models.CASCADE, max_length=50, null=True)
    name = models.CharField(max_length=50, null=True)
    company = models.CharField(max_length=50, null=True)
    address = models.CharField(max_length=50, null=True)
    contact = models.CharField(max_length=50, null=True)
    position = models.CharField(max_length=50, null=True)
    porfile = models.FileField(upload_to='media/profile', null=True)

    def __str__(self):
        return self.name or str(self.user)
    
class JobSeekerProfileModel(models.Model):
    user = models.OneToOneField(CustomUserModel, on_delete=models.CASCADE, max_length=50, null=True)
    name = models.CharField(max_length=50, null=True)
    email = models.CharField(max_length=50, null=True)
    phone = models.CharField(max_length=50, null=True)
    skills = models.CharField(max_length=200, null=True)
    resume = models.FileField(null=True)

    def __str__(self):
        return self.name or str(self.user)
    
class JobPostModel(models.Model):
    user= models.ForeignKey(CustomUserModel, on_delete=models.CASCADE, null=True)
    title = models.CharField(max_length=50, null=True)
    salary = models.CharField(max_length=50, null=True)
    position = models.CharField(max_length=50, null=True)
    address = models.CharField(max_length=50, null=True)
    number_of_opening = models.IntegerField( null=True)
    short_job_description = models.CharField(max_length=150, null=True)
    job_description = models.CharField(max_length=250, null=True)
    category = models.CharField(max_length=50, null=True)

    def __str__(self):
        return self.title or "Job"
    
    
class ApplyJobModel(models.Model):
    STATUS =[
        ('Pending', 'Pending'),
        ('Shortlisted', 'Shortlisted'),
        ('Confirmed', 'Confirmed'),
        ('Rejected', 'Rejected'),
    ]
    job_seeker = models.ForeignKey(JobSeekerProfileModel, on_delete=models.CASCADE, null=True)
    job =models.ForeignKey(JobPostModel,max_length=50, on_delete=models.CASCADE)
    status = models.CharField(choices=STATUS, max_length=50, null=True)

    def __str__(self):
        return f"{self.job_seeker}-{self.job}-{self.status},"
    


    

    
from django import forms
from .models import *
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm


class CustomUserForm(UserCreationForm):

    class Meta:
        model = CustomUserModel
        fields = ['username', 'email', 'password1', 'password2', 'user_type']

class AuthForm(AuthenticationForm):

    class Meta:
        model = CustomUserModel
        fields = ['username', 'password']

class RecruiterProfileForm(forms.ModelForm):
    class Meta:
        model = RecruiterProfileModel
        fields = '__all__'
        exclude = ['user']
        
class SeekerForm(forms.ModelForm):
    class Meta:
        model = JobSeekerProfileModel
        fields = '__all__'
        exclude = ['user']

class JobPostForm(forms.ModelForm):
    class Meta:
        model = JobPostModel
        fields = '__all__'
        exclude = ['user']

        widgets= {
            'deadline': forms.DateInput(attrs={'type': 'date'})
        }

class JobApplyForm(forms.ModelForm):
    class Meta:
        model = RecruiterProfileModel
        fields = '__all__'
        


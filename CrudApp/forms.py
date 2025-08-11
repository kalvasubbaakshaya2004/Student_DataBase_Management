from django import forms
from django.forms import ModelForm
from CrudApp.models import Register
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from CrudApp.models import Profile
class Reg(forms.ModelForm):
    class Meta:
        model=Register
        fields=['name','mobile_no','age','gender','branch']
        widgets={
            'name':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter Your Name'}),
            'mobile_no':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter Your Mobile Number'}),
            'age':forms.NumberInput(attrs={'class':'form-control','placeholder':'Enter Your Age'}),
            'gender':forms.RadioSelect(attrs={'type':'radio','placeholder':'Select Your Gender'}),
              'branch':forms.Select(attrs={'class':'form-control'}),                               
                }
class RegistrationForm(UserCreationForm):
    class Meta:
        model=User
        fields=['first_name','last_name','username','email']
        widgets={
            'first_name':forms.TextInput(attrs={'class':'form-control'}),
            'last_name':forms.TextInput(attrs={'class':'form-control'}),
            'username':forms.TextInput(attrs={'class':'form-control'}),
            'email':forms.EmailInput(attrs={'class':'form-control'})
        }
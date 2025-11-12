from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import WaterLog

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super(SignUpForm, self).__init__(*args, **kwargs)
        
        for i in ['username', 'email', 'password1', 'password2']:
            self.fields[i].help_text = None

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('Already registered this email')
        return email
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.username = self.cleaned_data['email']
        user.set_password(self.cleaned_data['password1'])  # Important
        if commit:
            user.save()
        return user
    
class EmailLoginForm(forms.Form):
    email = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(attrs={'placeholder': 'Enter your email'})
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={'placeholder': 'Enter your password'})
    )



class WaterForm(forms.ModelForm):
    class Meta:
        model = WaterLog
        fields = ['amount']

class DateDiffForm(forms.Form):
    date1 = forms.DateField(widget=forms.DateInput(attrs={'type':'date'}))
    date2 = forms.DateField(widget=forms.DateInput(attrs={'type':'date'}))
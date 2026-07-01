from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import Student


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Username'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Password'
        })
    )


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'name', 'roll_number',
            'subject1', 'subject1_marks',
            'subject2', 'subject2_marks',
            'subject3', 'subject3_marks',
            'subject4', 'subject4_marks',
            'subject5', 'subject5_marks',
        ]
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Student Name'}),
            'roll_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Roll Number'}),
            'subject1': forms.TextInput(attrs={'class': 'form-control'}),
            'subject1_marks': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'subject2': forms.TextInput(attrs={'class': 'form-control'}),
            'subject2_marks': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'subject3': forms.TextInput(attrs={'class': 'form-control'}),
            'subject3_marks': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'subject4': forms.TextInput(attrs={'class': 'form-control'}),
            'subject4_marks': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'subject5': forms.TextInput(attrs={'class': 'form-control'}),
            'subject5_marks': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
        }
    
    def clean_name(self):
        name = self.cleaned_data.get('name')
        if not name.replace(' ', '').isalpha():
            raise forms.ValidationError("Name should only contain letters and spaces.")
        return name.title()
    
    def clean_subject1_marks(self):
        return self._validate_marks(self.cleaned_data.get('subject1_marks'))
    
    def clean_subject2_marks(self):
        return self._validate_marks(self.cleaned_data.get('subject2_marks'))
    
    def clean_subject3_marks(self):
        return self._validate_marks(self.cleaned_data.get('subject3_marks'))
    
    def clean_subject4_marks(self):
        return self._validate_marks(self.cleaned_data.get('subject4_marks'))
    
    def clean_subject5_marks(self):
        return self._validate_marks(self.cleaned_data.get('subject5_marks'))
    
    def _validate_marks(self, marks):
        if marks < 0 or marks > 100:
            raise forms.ValidationError("Marks must be between 0 and 100.")
        return marks

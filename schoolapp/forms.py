from random import choices

from django import forms
from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields=['firstname','lastname','age','course']
        widgets = {
            'firstname':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter First Name'}),
            'lastname': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Last Name'}),
            'age':forms.NumberInput(attrs={'class': 'form-control'}),
            'course':forms.Select(choices=[
                ('MIT','MIT'),
                ('Cyber Security','Cyber Security'),
                ('AI','AI'),
                ('Data Science','Data Science'),
            ]
            ,attrs={'class':'form-control'}),

        }
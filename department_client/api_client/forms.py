from django import forms

class DepartmentForm(forms.Form):
    name = forms.CharField(max_length=100)
    location = forms.CharField(max_length=100)
    head_of_department = forms.CharField(max_length=100, required=False)

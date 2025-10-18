import requests
from django.shortcuts import render, redirect
from .forms import DepartmentForm

API_BASE = 'http://127.0.0.1:5000'

def department_list(request):
    response = requests.get(f'{API_BASE}/departments')
    departments = response.json()
    return render(request, 'api_client/departments.html', {'departments': departments})

def department_detail(request, id):
    response = requests.get(f'{API_BASE}/departments/{id}')
    department = response.json()
    return render(request, 'api_client/department_detail.html', {'department': department})

def department_create(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            requests.post(f'{API_BASE}/departments', json=form.cleaned_data)
            return redirect('department_list')
    else:
        form = DepartmentForm()
    return render(request, 'api_client/department_form.html', {'form': form, 'action': 'Add'})

def department_update(request, id):
    response = requests.get(f'{API_BASE}/departments/{id}')
    department = response.json()
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            requests.put(f'{API_BASE}/departments/{id}', json=form.cleaned_data)
            return redirect('department_list')
    else:
        form = DepartmentForm(initial=department)
    return render(request, 'api_client/department_form.html', {'form': form, 'action': 'Edit'})

def department_delete(request, id):
    requests.delete(f'{API_BASE}/departments/{id}')
    return redirect('department_list')

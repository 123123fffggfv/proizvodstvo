from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from .models import Project, Task, Client, Employee, TimeLog, Department
from .forms import RegisterForm, LoginForm, ProjectForm, TaskForm, ClientForm, EmployeeForm, TimeLogForm

# ============ АВТОРИЗАЦИЯ И РЕГИСТРАЦИЯ ============

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Регистрация прошла успешно!')
            return redirect('index')
    else:
        form = RegisterForm()
    return render(request, 'projects/register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Добро пожаловать, {username}!')
                return redirect('index')
        messages.error(request, 'Неверное имя пользователя или пароль')
    else:
        form = LoginForm()
    return render(request, 'projects/login.html', {'form': form})

def user_logout(request):
    logout(request)
    messages.info(request, 'Вы вышли из системы')
    return redirect('index')

# ============ ГЛАВНАЯ СТРАНИЦА ============

@login_required
def index(request):
    projects = Project.objects.all()
    tasks = Task.objects.all()
    clients = Client.objects.all()
    employees = Employee.objects.all()
    return render(request, 'projects/index.html', {
        'projects': projects,
        'tasks': tasks,
        'clients': clients,
        'employees': employees,
    })

# ============ CRUD ДЛЯ ПРОЕКТОВ ============

class ProjectListView(LoginRequiredMixin, ListView):
    model = Project
    template_name = 'projects/project_list.html'
    context_object_name = 'projects'
    paginate_by = 10

class ProjectDetailView(LoginRequiredMixin, DetailView):
    model = Project
    template_name = 'projects/project_detail.html'
    context_object_name = 'project'

class ProjectCreateView(LoginRequiredMixin, CreateView):
    model = Project
    form_class = ProjectForm
    template_name = 'projects/project_form.html'
    success_url = reverse_lazy('project_list')

class ProjectUpdateView(LoginRequiredMixin, UpdateView):
    model = Project
    form_class = ProjectForm
    template_name = 'projects/project_form.html'
    success_url = reverse_lazy('project_list')

class ProjectDeleteView(LoginRequiredMixin, DeleteView):
    model = Project
    template_name = 'projects/project_confirm_delete.html'
    success_url = reverse_lazy('project_list')

# ============ CRUD ДЛЯ ЗАДАЧ ============

class TaskListView(LoginRequiredMixin, ListView):
    model = Task
    template_name = 'projects/task_list.html'
    context_object_name = 'tasks'
    paginate_by = 10

class TaskDetailView(LoginRequiredMixin, DetailView):
    model = Task
    template_name = 'projects/task_detail.html'
    context_object_name = 'task'

class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    form_class = TaskForm
    template_name = 'projects/task_form.html'
    success_url = reverse_lazy('task_list')

class TaskUpdateView(LoginRequiredMixin, UpdateView):
    model = Task
    form_class = TaskForm
    template_name = 'projects/task_form.html'
    success_url = reverse_lazy('task_list')

class TaskDeleteView(LoginRequiredMixin, DeleteView):
    model = Task
    template_name = 'projects/task_confirm_delete.html'
    success_url = reverse_lazy('task_list')

# ============ CRUD ДЛЯ КЛИЕНТОВ ============

class ClientListView(LoginRequiredMixin, ListView):
    model = Client
    template_name = 'projects/client_list.html'
    context_object_name = 'clients'
    paginate_by = 10

class ClientDetailView(LoginRequiredMixin, DetailView):
    model = Client
    template_name = 'projects/client_detail.html'
    context_object_name = 'client'

class ClientCreateView(LoginRequiredMixin, CreateView):
    model = Client
    form_class = ClientForm
    template_name = 'projects/client_form.html'
    success_url = reverse_lazy('client_list')

class ClientUpdateView(LoginRequiredMixin, UpdateView):
    model = Client
    form_class = ClientForm
    template_name = 'projects/client_form.html'
    success_url = reverse_lazy('client_list')

class ClientDeleteView(LoginRequiredMixin, DeleteView):
    model = Client
    template_name = 'projects/client_confirm_delete.html'
    success_url = reverse_lazy('client_list')

# ============ CRUD ДЛЯ СОТРУДНИКОВ ============

class EmployeeListView(LoginRequiredMixin, ListView):
    model = Employee
    template_name = 'projects/employee_list.html'
    context_object_name = 'employees'
    paginate_by = 10

class EmployeeDetailView(LoginRequiredMixin, DetailView):
    model = Employee
    template_name = 'projects/employee_detail.html'
    context_object_name = 'employee'

class EmployeeCreateView(LoginRequiredMixin, CreateView):
    model = Employee
    form_class = EmployeeForm
    template_name = 'projects/employee_form.html'
    success_url = reverse_lazy('employee_list')

class EmployeeUpdateView(LoginRequiredMixin, UpdateView):
    model = Employee
    form_class = EmployeeForm
    template_name = 'projects/employee_form.html'
    success_url = reverse_lazy('employee_list')

class EmployeeDeleteView(LoginRequiredMixin, DeleteView):
    model = Employee
    template_name = 'projects/employee_confirm_delete.html'
    success_url = reverse_lazy('employee_list')

# ============ CRUD ДЛЯ ТАЙМ-ЛОГОВ ============

class TimeLogListView(LoginRequiredMixin, ListView):
    model = TimeLog
    template_name = 'projects/timelog_list.html'
    context_object_name = 'timelogs'
    paginate_by = 10

class TimeLogCreateView(LoginRequiredMixin, CreateView):
    model = TimeLog
    form_class = TimeLogForm
    template_name = 'projects/timelog_form.html'
    success_url = reverse_lazy('timelog_list')

class TimeLogUpdateView(LoginRequiredMixin, UpdateView):
    model = TimeLog
    form_class = TimeLogForm
    template_name = 'projects/timelog_form.html'
    success_url = reverse_lazy('timelog_list')

class TimeLogDeleteView(LoginRequiredMixin, DeleteView):
    model = TimeLog
    template_name = 'projects/timelog_confirm_delete.html'
    success_url = reverse_lazy('timelog_list')
from django.urls import path
from . import views

urlpatterns = [
    # ============ АВТОРИЗАЦИЯ И РЕГИСТРАЦИЯ ============
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    # ============ ГЛАВНАЯ СТРАНИЦА ============
    path('', views.index, name='index'),

    # ============ ПРОЕКТЫ ============
    path('projects/', views.ProjectListView.as_view(), name='project_list'),
    path('projects/<int:pk>/', views.ProjectDetailView.as_view(), name='project_detail'),
    path('projects/create/', views.ProjectCreateView.as_view(), name='project_create'),
    path('projects/<int:pk>/update/', views.ProjectUpdateView.as_view(), name='project_update'),
    path('projects/<int:pk>/delete/', views.ProjectDeleteView.as_view(), name='project_delete'),

    # ============ ЗАДАЧИ ============
    path('tasks/', views.TaskListView.as_view(), name='task_list'),
    path('tasks/<int:pk>/', views.TaskDetailView.as_view(), name='task_detail'),
    path('tasks/create/', views.TaskCreateView.as_view(), name='task_create'),
    path('tasks/<int:pk>/update/', views.TaskUpdateView.as_view(), name='task_update'),
    path('tasks/<int:pk>/delete/', views.TaskDeleteView.as_view(), name='task_delete'),

    # ============ КЛИЕНТЫ ============
    path('clients/', views.ClientListView.as_view(), name='client_list'),
    path('clients/<int:pk>/', views.ClientDetailView.as_view(), name='client_detail'),
    path('clients/create/', views.ClientCreateView.as_view(), name='client_create'),
    path('clients/<int:pk>/update/', views.ClientUpdateView.as_view(), name='client_update'),
    path('clients/<int:pk>/delete/', views.ClientDeleteView.as_view(), name='client_delete'),

    # ============ СОТРУДНИКИ ============
    path('employees/', views.EmployeeListView.as_view(), name='employee_list'),
    path('employees/<int:pk>/', views.EmployeeDetailView.as_view(), name='employee_detail'),
    path('employees/create/', views.EmployeeCreateView.as_view(), name='employee_create'),
    path('employees/<int:pk>/update/', views.EmployeeUpdateView.as_view(), name='employee_update'),
    path('employees/<int:pk>/delete/', views.EmployeeDeleteView.as_view(), name='employee_delete'),

    # ============ ТАЙМ-ЛОГИ ============
    path('timelogs/', views.TimeLogListView.as_view(), name='timelog_list'),
    path('timelogs/create/', views.TimeLogCreateView.as_view(), name='timelog_create'),
    path('timelogs/<int:pk>/update/', views.TimeLogUpdateView.as_view(), name='timelog_update'),
    path('timelogs/<int:pk>/delete/', views.TimeLogDeleteView.as_view(), name='timelog_delete'),
]
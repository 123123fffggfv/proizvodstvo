from django.contrib import admin
from .models import Department, Employee, Client, Project, Task, TimeLog

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'phone', 'created_at']
    search_fields = ['name']

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['id', 'last_name', 'first_name', 'position', 'department', 'email']
    search_fields = ['last_name', 'first_name', 'email']

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'contact_person', 'phone', 'email']
    search_fields = ['name', 'contact_person']

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'client', 'manager', 'budget', 'status', 'start_date', 'end_date']
    list_filter = ['status', 'client']
    search_fields = ['name', 'description']

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'project', 'assignee', 'status', 'priority', 'due_date']
    list_filter = ['status', 'priority']
    search_fields = ['name', 'description']

@admin.register(TimeLog)
class TimeLogAdmin(admin.ModelAdmin):
    list_display = ['id', 'task', 'employee', 'date', 'hours']
    search_fields = ['description']
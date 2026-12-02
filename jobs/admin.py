from django.contrib import admin
from .models import Job, Application


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'company',
        'location',
        'salary',
        'created_at',
    )

    search_fields = ('title', 'company', 'location')

    list_filter = ('location', 'created_at')

    ordering = ('-created_at',)


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):

    list_display = (
        'applicant_name',
        'email',
        'phone',
        'job',
        'applied_at',
    )

    search_fields = ('applicant_name', 'email', 'phone')

    list_filter = ('applied_at',)

    ordering = ('-applied_at',)
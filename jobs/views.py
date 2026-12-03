from django.shortcuts import render
from .models import Job, Application
from django.shortcuts import get_object_or_404
from .forms import ApplicationForm
from django.shortcuts import redirect
from django.db.models import Q
from django.core.paginator import Paginator
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.admin.views.decorators import staff_member_required
from django.utils import timezone

def job_list(request):
    query = request.GET.get('search', '')
    location = request.GET.get('location', '')

    jobs = Job.objects.all().order_by('-created_at')
    total_jobs = Job.objects.count()

    if query:
        jobs = jobs.filter(
            Q(title__icontains=query) |
            Q(company__icontains=query)
        )

    if location:
        jobs = jobs.filter(location__icontains=location)

    locations = Job.objects.values_list(
        'location', flat=True
    ).distinct()

    paginator = Paginator(jobs, 2)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    return render(request, 'jobs/job_list.html', {
        
        'jobs': page_obj,
        'page_obj': page_obj,
        'query': query,
        'locations': locations,
        'selected_location': location,
        'total_jobs': total_jobs,
    })

def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    return render(request, 'jobs/job_detail.html', {'job': job})



def apply_for_job(request, pk):
    job = get_object_or_404(Job, pk=pk)

    if request.method == 'POST':
        form = ApplicationForm(request.POST)

        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.save()

            try:
                send_mail(
                    subject='Job Application Successful',
                    message=f'Hello {application.applicant_name}, your application for {job.title} has been received successfully.',
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[application.email],
                    fail_silently=True,
                )
            except Exception as e:
                print("Email sending failed:", e)

            return render(request, 'jobs/success.html', {'job': job})

    else:
        form = ApplicationForm()

    return render(request, 'jobs/apply.html', {
        'form': form,
        'job': job
    })


@staff_member_required
def admin_dashboard(request):

    total_jobs = Job.objects.count()
    total_applications = Application.objects.count()

    latest_jobs = Job.objects.order_by('-created_at')[:5]

    recent_applications = Application.objects.order_by('-applied_at')[:5]

    return render(request, 'jobs/dashboard.html', {
        'total_jobs': total_jobs,
        'total_applications': total_applications,
        'latest_jobs': latest_jobs,
        'recent_applications': recent_applications,
    })    
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Job, Application
from django.db.models import Q

def home(request):
    query = request.GET.get('q', '')
    jobs = Job.objects.filter(Q(title__icontains=query) | Q(company__icontains=query) | Q(location__icontains=query))
    applied_ids = []
    if request.user.is_authenticated:
        applied_ids = Application.objects.filter(applicant=request.user).values_list('job_id', flat=True)
    return render(request, 'jobs/home.html', {'jobs': jobs, 'applied_ids': applied_ids, 'query': query})
@login_required(login_url='login')
def apply_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    already = Application.objects.filter(job=job, applicant=request.user).exists()
    if not already:
        Application.objects.create(job=job, applicant=request.user)
    return redirect('home')
@login_required(login_url='login')
def my_applications(request):
    applications = Application.objects.filter(applicant=request.user).order_by('-applied_at')
    return render(request, 'jobs/my_applications.html', {'applications': applications})
@login_required(login_url='login')
def post_job(request):
    if request.method == 'POST':
        Job.objects.create(
            title=request.POST['title'],
            company=request.POST['company'],
            location=request.POST['location'],
            salary=request.POST['salary'],
            description=request.POST['description'],
            recruiter=request.user
        )
        return redirect('home')
    return render(request, 'jobs/post_job.html')
@login_required(login_url='login')
def edit_job(request, job_id):
    job = get_object_or_404(Job, id=job_id, recruiter=request.user)
    if request.method == 'POST':
        job.title = request.POST['title']
        job.company = request.POST['company']
        job.location = request.POST['location']
        job.salary = request.POST['salary']
        job.description = request.POST['description']
        job.save()
        return redirect('home')
    return render(request, 'jobs/post_job.html', {'job': job})

@login_required(login_url='login')
def delete_job(request, job_id):
    job = get_object_or_404(Job, id=job_id, recruiter=request.user)
    if request.method == 'POST':
        job.delete()
    return redirect('home')
def job_detail(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    return render(request, 'jobs/job_detail.html', {'job': job})
@login_required(login_url='login')
def received_applications(request):
    if request.method == 'POST':
        app = Application.objects.get(id=request.POST['app_id'])
        app.status = request.POST['status']
        app.save()
        return redirect('received_applications')
    apps = Application.objects.filter(job__recruiter=request.user)
    return render(request, 'jobs/received.html', {'apps': apps})
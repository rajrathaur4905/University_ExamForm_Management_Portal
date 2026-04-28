from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import ExamSubmissionForm
# Create your views here.

@login_required(login_url = 'login')
def dashboard(request):
    return render(request, 'dashboard.html')

@login_required(login_url = 'login')
def fill_exam_form(request):
    if request.method == 'POST':
        form = ExamSubmissionForm(request.POST)
        if form.is_valid():
            exam_form = form.save(commit=False)
            exam_form.student = request.user
            form.save()
            return redirect('success')
    else:
        form = ExamSubmissionForm()
    return render(request, 'exam_form.html', {'form': form})


@login_required(login_url = 'login')
def success(request):
    return render(request, 'success.html')
from django.shortcuts import render, redirect
from .forms import SignUpForm, WaterLogForm, DateRangeForm
from .models import WaterLog
from django.utils.timezone import now
from django.db.models.functions import TruncDate
from django.utils.timezone import localdate
from django.contrib import messages
from django.shortcuts import get_object_or_404
from django.db import models
from datetime import date
from django.core.paginator import Paginator
from django.db.models import Q
from django.contrib.auth.decorators import login_required



def signup_user(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST or None)
        if form.is_valid():
            user = form.save(commit=False)
            user.username = user.username.lower()
            user.save()
            # login(request, user)
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, "registration/signup.html", {'form':form})

@login_required
def home(request):
    today = localdate()
    today_log = (
        WaterLog.objects
        .annotate(log_date=TruncDate("created_at"))
        .filter(user=request.user, log_date=today)
        .first()
    )
    return render(request, "home.html", {"today_log": today_log})

@login_required
def history(request):
    today = now().date()
    logs = WaterLog.objects.filter(user=request.user
                                   ).exclude(created_at__date=today).order_by('-created_at')
    paginator=Paginator(logs, 1)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'history.html', {'page_obj':page_obj})

@login_required
def add_water(request):
    today = date.today()

    if WaterLog.objects.filter(user=request.user, created_at__date=today).exists():
        messages.error(request, "Intake already")
        return redirect('home')
    
    if request.method == 'POST':
        form = WaterLogForm(request.POST)
        if form.is_valid():
            water_log = form.save(commit=False)
            water_log.user = request.user
            water_log.save()
            return redirect('home')
    else:
        form = WaterLogForm()
    return render(request, 'add_water.html', {'form':form})

@login_required
def edit_water(request, pk):
    log = get_object_or_404(WaterLog, id=pk, user=request.user)
    if request.method == 'POST':
        form = WaterLogForm(request.POST, instance=log)
        if form.is_valid():
            form.save()
            messages.success(request, 'Updated')
            return redirect('home')
    else:
        form = WaterLogForm()
    return render(request, 'add_water.html', {'form':form})

@login_required
def delete_water(request, pk):
    log = get_object_or_404(WaterLog, id=pk, user=request.user)
    if request.method == "POST":
        log.delete()
        messages.success(request, "Water intake deleted!")
        return redirect('home')
    return render(request, 'confirm_delete.html', {'log': log})

@login_required
def intake_difference(request):
    result = None
    if request.method == "POST":
        form = DateRangeForm(request.POST)
        if form.is_valid():
            start = form.cleaned_data['start_date']
            end = form.cleaned_data['end_date']

            total = WaterLog.objects.filter(
                user=request.user,
                created_at__date__range=[start, end]
            ).aggregate(total=models.Sum('amount'))['total'] or 0

            result = f"Total intake between {start} and {end}: {total} L"
    else:
        form = DateRangeForm()
    return render(request, 'intake_difference.html', {'form': form, 'result': result})

from multiprocessing import AuthenticationError
from os import *
from pyexpat.errors import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.db.models import Sum, Count, Avg
from django.utils import timezone
from datetime import timedelta

from poultry_management.settings import LOGIN_URL
from .models import *
from .forms import *

def home(request):
    return render(request, 'poultry/home.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            # Login successful
            login(request,user)
            return redirect('dashboard')  
        else:
            messages.error(request, 'Invalid username or password.')
            return redirect('login')
    
    return render(request, 'poultry/login.html')

@login_required
def dashboard(request):
    total_flocks = Flock.objects.filter(status='active').count()
    total_eggs = EggCollection.objects.aggregate(total=Sum('total_eggs'))['total'] or 0
    total_sales = Sale.objects.aggregate(total=Sum('total_amount'))['total'] or 0
    total_expenses = Expense.objects.aggregate(total=Sum('amount'))['total'] or 0
    
    # Recent activities
    recent_egg_collections = EggCollection.objects.order_by('-collection_date')[:5]
    recent_health_records = HealthRecord.objects.order_by('-record_date')[:5]
    
    # Flock status
    flock_status = Flock.objects.values('status').annotate(count=Count('id'))
    
    context = {
        'total_flocks': total_flocks,
        'total_eggs': total_eggs,
        'total_sales': total_sales,
        'total_expenses': total_expenses,
        'profit': total_sales - total_expenses,
        'recent_egg_collections': recent_egg_collections,
        'recent_health_records': recent_health_records,
        'flock_status': flock_status,
    }
    return render(request, 'poultry/dashboard.html', context)

@login_required
def flock_list(request):
    flocks = Flock.objects.all()
    return render(request, 'poultry/flock_list.html', {'flocks': flocks})

@login_required
def flock_form(request):
    if request.method == 'POST':
        form = FlockForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('flock_list')
    else:
        form = FlockForm()

    return render(request, 'poultry/flock_form.html')

@login_required
def flock_detail(request, flock_id):
    return render(request, 'poultry/flock_detail.html')

@login_required
def flock_detail(request, pk):
    flock = get_object_or_404(Flock, pk=pk)
    egg_collections = EggCollection.objects.filter(flock=flock).order_by('-collection_date')
    health_records = HealthRecord.objects.filter(flock=flock).order_by('-record_date')
    feed_consumption = FeedConsumption.objects.filter(flock=flock).order_by('-date')
    
    context = {
        'flock': flock,
        'egg_collections': egg_collections,
        'health_records': health_records,
        'feed_consumption': feed_consumption,
    }
    return render(request, 'poultry/flock_detail.html', context)

@login_required
def egg_collection_list(request):
    collections = EggCollection.objects.all().order_by('-collection_date')
    return render(request, 'poultry/egg_collection_list.html', {'collections': collections})

@login_required
def health_record_list(request):
    records = HealthRecord.objects.all().order_by('-record_date')
    return render(request, 'poultry/health_record_list.html', {'records': records})

@login_required
def add_flock(request):
    if request.method == 'POST':
        form = FlockForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('flock_list')
    else:
        form = FlockForm()
    return render(request, 'poultry/flock_form.html', {'form': form})

@login_required
def add_egg_collection(request):
    if request.method == 'POST':
        form = EggCollectionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('egg_collection_list')
    else:
        form = EggCollectionForm()
    return render(request, 'poultry/egg_collection_form.html', {'form': form})

@login_required
def reports(request):
    # Monthly egg production
    today = timezone.now().date()
    thirty_days_ago = today - timedelta(days=30)
    
    monthly_eggs = EggCollection.objects.filter(
        collection_date__gte=thirty_days_ago
    ).aggregate(total=Sum('total_eggs'))['total'] or 0
    
    # Feed consumption
    feed_consumption = FeedConsumption.objects.values('feed__name').annotate(
        total=Sum('quantity_kg')
    ).order_by('-total')
    
    # Health issues
    health_issues = HealthRecord.objects.values('disease').annotate(
        count=Count('id')
    ).order_by('-count')
    
    context = {
        'monthly_eggs': monthly_eggs,
        'feed_consumption': feed_consumption,
        'health_issues': health_issues,
    }
    return render(request, 'poultry/reports.html', context)

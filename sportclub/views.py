from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView
from rest_framework import viewsets
from .models import Athlete
from .forms import AthleteForm
from .serializers import AthleteSerializer


@login_required(login_url='login')
def athlete_list(request):
    athletes = Athlete.objects.select_related('coach').all()
    return render(request, 'sportclub/athlete_list.html', {'athletes': athletes})


class AthleteListView(LoginRequiredMixin, ListView):
    model = Athlete
    template_name = 'sportclub/athlete_list.html'
    context_object_name = 'athletes'
    login_url = 'login'


def athlete_detail(request, id):
    athlete = get_object_or_404(Athlete, id=id)
    return render(request, 'sportclub/athlete_detail.html', {'athlete': athlete})


def athlete_create(request):
    if request.method == 'POST':
        form = AthleteForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('athlete_list')
    else:
        form = AthleteForm()
    return render(request, 'sportclub/athlete_form.html', {'form': form})


def athlete_update(request, id):
    athlete = get_object_or_404(Athlete, id=id)
    if request.method == 'POST':
        form = AthleteForm(request.POST, request.FILES, instance=athlete)
        if form.is_valid():
            form.save()
            return redirect('athlete_detail', id=athlete.id)
    else:
        form = AthleteForm(instance=athlete)
    return render(request, 'sportclub/athlete_form.html', {'form': form})


def athlete_delete(request, pk):
    athlete = get_object_or_404(Athlete, pk=pk)
    if request.method == 'POST':
        athlete.delete()
        return redirect('athlete_list')
    return render(request, 'sportclub/athlete_detail.html', {'athlete': athlete})


@login_required(login_url='login')
def my_profile(request):
    athlete = Athlete.objects.filter(user=request.user).first()
    if not athlete:
        return render(request, 'sportclub/no_profile.html')
    return render(request, 'sportclub/athlete_detail.html', {'athlete': athlete})


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('athlete_list')
    else:
        form = UserCreationForm()
    return render(request, 'sportclub/register.html', {'form': form})


class AthleteViewSet(viewsets.ModelViewSet):
    queryset = Athlete.objects.all()
    serializer_class = AthleteSerializer
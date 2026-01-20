from django.shortcuts import render, redirect
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.contrib.auth.views import LoginView
from django.views.generic import ListView, DetailView
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Car, Race
from .forms import ModificationsForm, RaceForm


# Define the home view function
class Home(LoginView):
    template_name = 'home.html'

def about(request):
    return render(request, 'about.html')

@login_required
def car_index(request):
    cars = Car.objects.filter(user=request.user)
    return render(request, 'cars/index.html', { 'cars': cars})

@login_required
def car_detail(request, car_id):
    car = Car.objects.get(id=car_id)
    races_not_joined = Race.objects.exclude(id__in = car.races.all().values_list('id'))
    modification_form = ModificationsForm()
    return render(request, 'cars/detail.html', {'car' : car, 'modification_form' : modification_form, 'races': races_not_joined })

@login_required
def add_modification(request, car_id):
    form = ModificationsForm(request.POST)
    if form.is_valid():
        new_modifications = form.save(commit=False)
        new_modifications.car_id = car_id
        new_modifications.save()
    return redirect('car-detail', car_id=car_id)


class CarCreate(LoginRequiredMixin, CreateView):
    model = Car
    fields = ['make', 'model', 'wins', 'style_points']
    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)



class CarUpdate(LoginRequiredMixin, UpdateView):
    model = Car
    fields = ['model', 'wins', 'style_points']


class CarDelete(LoginRequiredMixin, DeleteView):
    model = Car
    success_url = '/nfsc/'


class RaceCreate(LoginRequiredMixin, CreateView):
    model = Race
    form_class = RaceForm


class RaceList(LoginRequiredMixin, ListView):
    model = Race


class RaceDetail(LoginRequiredMixin, DetailView):
    model = Race


class RaceUpdate(LoginRequiredMixin, UpdateView):
    model = Race
    fields = ['date', 'duration']


class RaceDelete(LoginRequiredMixin, DeleteView):
    model = Race
    success_url = '/races/'

@login_required
def associate_race(request, car_id, race_id):
    Car.objects.get(id=car_id).races.add(race_id)
    return redirect('car-detail', car_id=car_id)

@login_required
def remove_race(request, car_id, race_id):
    car = Car.objects.get(id=car_id)
    race = Race.objects.get(id=race_id)
    car.races.remove(race)
    car.save()
    return redirect('car-detail', car_id=car.id)

def signup(request):
    error_message = ''
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('car-index')
        else:
            error_message = 'Invalid sign up - try again'
    form = UserCreationForm()
    context = {'form': form, 'error_message': error_message}
    return render(request, 'signup.html', context)

    


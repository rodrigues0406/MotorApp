from django.shortcuts import render
from django.views.generic import ListView, CreateView, DeleteView, UpdateView
from django.urls import reverse_lazy
from .models import Sensor, Motor, SensorMotor, DadosSensor 
from .form import SensorForm, MotorForm, SensorMotor, DadosSensor


class SensorListView(ListView):
    model = Sensor
    template_name = 'sensor_list.html'


class SensorCreateView(CreateView):
    model = Sensor
    form_class = SensorForm
    template_name = 'sensor_form.html'
    success_url = reverse_lazy('sensor_list')


class SensorUpdateView(UpdateView):
    model = Sensor
    form_class = SensorForm
    template_name = 'sensor_form.html'
    success_url = reverse_lazy('sensor_list')



class SensorDeleteView(DeleteView):
    model = Sensor 
    template_name = 'sensor_confirm_delete.html'
    success_url = reverse_lazy('animal_list')


class MotorListView(ListView):
    model = Motor
    template_name = 'motor_list.html'


class MotorCreateView(CreateView):
    model = Motor 
    form_class = MotorForm
    template_name = 'motor_form.html'
    success_url = reverse_lazy('motor_list')


class MotorUpdateView(UpdateView):
    model = Motor 
    form_class = MotorForm
    template_name = 'motor_form.html'
    success_url = reverse_lazy('motor_list')



class SensorMotorDeleteView(DeleteView):
    model = SensorMotor 
    template_name = 'sensormotor_confirm_delete.html'
    success_url = reverse_lazy('sensormotor_list')
    

class SensorMotorListView(ListView):
    model = SensorMotor
    template_name = 'sensormotor_list.html'


class SensorMotorCreateView(CreateView):
    model = SensorMotor 
    form_class = SensorMotorForm
    template_name = 'sensormotor_form.html'
    success_url = reverse_lazy('sensormotor_list')


class sensorMotorUpdateView(UpdateView):
    model = SensorMotor 
    form_class = SensorMotorForm
    template_name = 'sensormotor_form.html'
    success_url = reverse_lazy('sensormotor_list')



class SensorDoMotorDeleteView(DeleteView):
    model = SensorMotor 
    template_name = 'sensormotor_confirm_delete.html'
    success_url = reverse_lazy('sensordomotor_list')
    


class DadosSensorListView(ListView):
    model = DadosSensor
    template_name = 'dadossensor_list.html'


class DadosSensorCreateView(CreateView):
    model = DadosSensor
    form_class = DadosSenhorForm
    template_name = 'dadossensor_form.html'
    success_url = reverse_lazy('dadossensor_list')


class DadosSensorUpdateView(UpdateView):
    model = DadosSensor
    form_class = DadosSensorForm
    template_name = 'dadossensor_form.html'
    success_url = reverse_lazy('dadossensor_list')



class DadosSensorDeleteView(DeleteView):
    model = DadosSensor 
    template_name = 'dadossensor_confirm_delete.html'
    success_url = reverse_lazy('dadossensor_list')
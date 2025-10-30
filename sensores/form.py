from django import forms
from .models import DadosSensor, SensorMotor, Sensor, Motor

class SensoresForm(forms.ModelForm):
    class Meta:

        model = Sensor
        Fields = {'SensorId', 'SensorNome', 'SensorTipo'}
        labels = {'SensorId' : 'SensorId', 'SensorNome' : 'Nome do sensor', 'SensorTipo':'Tipo do Sensor'}

class MotorForm(forms.ModelForm):
    class Meta:
        model = Motor
        Fields = {'MotorId', 'MotorMarca', 'MotorPotencia', 'MotorModelo', 'MotorDescrição'}
        labels = {'MotorId' : 'MotorId', 'MotorMarca' : 'Marca do Motor', 'MotorPotencia':'Potencia do Motor', 'MotorModelo': 'Modelo do Motor', 'MotorDescricao': 'Descrição do Motor'}

class SensorMotorForm(forms.ModelForm):
    class Meta:
        model = SensorMotor
        Fields = {'SensorDoMotorId', 'MotorId', 'SensorId'}
        labels = {'SensorDoMotorId' : 'SensorDoMotor','MotorId': 'MotorId' 'SensorId': 'SensorId'}

class DadosSensorForm(forms.ModelForm):
    class Meta:
        model = DadosSensor
        Fields = ['DadosSensorid', 'DataHora', 'Motorld', 'Sensorld', 'ValorId']
        labels = {'DadosSensorId' : 'Dados do sensor','DataHora': 'Data e Hora' 'MotorId': 'Id do Motor', 'SensorId':'Id do Sensor': 'ValorId': 'Id do Valor'}
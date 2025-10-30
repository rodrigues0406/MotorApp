from django.urls import path
from animal.views import SensorCreate, SensorList, SensorUpdate, SensorDelete, MotorCreate, MotorList, MotorUpdate, MotorDelete, SensorMotorCreate, SensorMotorList, SensorMotorDelete, SensorMotorUpdate, DadosSensorCreate, DadosSensorList, DadosSensorUpdate, DadosSensorDelete

urlpatterns = [
    path('sensor/', SensorList.as_view(), name='sensor_list'),
    path('sensor/novo/',SensorCreate.as_view(), name='sensor_create'),
    path('sensor/<int:pk>/editar/', SensorUpdate.as_view(), name='sensor_update'),
    path('sensor/<int:pk>/delete/', SensorDelete.as_view(), name='sensor_delete'),

    path('motor', MotorList.as_view(), name='motor_list'),
    path('motor/novo/', MotorCreate.as_view(), name='motor_create'),
    path('motor/<int:pk>/editar/', MotorUpdate.as_view(), name='motor_update'),
    path('motor/<int:pk>/delete/', MotorDelete.as_view(), name='motor_delete'),

    path('sensormotor/', SensorMotorList.as_view(), name='sensormotor_list'),
    path('sensormotor/novo/', SensorMotorCreate.as_view(), name='sensormotor_create'),
    path('sensormotor/<int:pk>/editar/', SensorMotorUpdate.as_view(), name='sensormotor_update'),
    path('sensor/<int:pk>/delete/', SensorMotorDelete.as_view(), name='sensormotor_delete'),

    path('dadossensor/', DadosSensorList.as_view(), name='dadossensor_list'),
    path('dadossensor/novo/', DadosSensorCreate.as_view(), name='dadossensor_create'),
    path('dadossensor/<int:pk>/editar/', DadosSensorUpdate.as_view(), name='dadossensor_update'),
    path('dadossensor/<int:pk>/delete/', DadosSensorDelete.as_view(), name='dadossensor_delete'),
]

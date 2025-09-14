from . import views
from django.urls import path


urlpatterns = [
    path("temperature/<str:latitude>/<str:longitude>/", views.current_hour_temp, name="temperature"),
    path("todays-temperature/<str:latitude>/<str:longitude>/", views.todays_temperature, name="today temperature"),
    path("air_quality_current/", views.current_air_quality),
    path("climate/weather/", views.today_climate_conditions),
    path("flood/information/", views.flood_information)
]



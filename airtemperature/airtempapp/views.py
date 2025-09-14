import requests, geocoder, json
from rest_framework.decorators import api_view
from rest_framework.response import Response
from datetime import datetime 
from rest_framework import serializers
from .models import Worldcities


from .serializers import AirQualityRequestSerializer, ClimateSerializer, FloodRequestSerializer




@api_view(["GET"])
def current_hour_temp(self, latitude, longitude):

    current_time = datetime.now()
    current_hour = current_time.hour 
    
    country_city = Worldcities.objects.filter(lat=latitude, lng=longitude).first()

    if not country_city:
        return Response({"message": "No country found for given coordinates"})

    endpoint = "https://api.open-meteo.com/v1/forecast"
    api_request = f"{endpoint}?latitude={latitude}&longitude={longitude}&hourly=temperature_2m"

    response = requests.get(api_request).json()
    current_temperature = response["hourly"]["temperature_2m"][current_hour]

    temp_dict = {"current_temp": current_temperature}
    
    temp_dict["country"] = country_city.country
    temp_dict["city"] = country_city.city

    return Response(temp_dict, status=200)



@api_view(["GET"])
def todays_temperature(self, latitude, longitude):


    endpoint = "https://api.open-meteo.com/v1/forecast"
    api_request = f"{endpoint}?latitude={latitude}&longitude={longitude}&hourly=temperature_2m"

    country_city = Worldcities.objects.filter(lat=latitude, lng=longitude).first()

    if not country_city:
        return Response({"message": "No country found for given coordinates"})

    response = requests.get(api_request).json()

    todays_temp = []
    temperature = response["hourly"]["temperature_2m"]
    time = response["hourly"]["time"]

    response["country"] = country_city.country
    response["city"] = country_city.city

    for k,v in zip(time, temperature):
        todays_temp.append({
            "current_date_hour": k,
            "temperature": v
        })

    response.pop("hourly")

    response["today_hourly_temperature"] = todays_temp

    return Response(response, status=200)



@api_view(["POST"])
def current_air_quality(request):

    serializer = AirQualityRequestSerializer(data=request.data)

    if serializer.is_valid():
        params = serializer.validated_data
        url = "https://air-quality-api.open-meteo.com/v1/air-quality"

        try:
            response = requests.get(url, params).json()

            country_city = Worldcities.objects.filter(lat=params["latitude"], lng=params["longitude"]).first()

            if not country_city:
                return Response({"message": "No country found for given coordinates"})

            response["country"] = country_city.country
            response["city"] = country_city.city

            return Response(response, status=200)
            
        
        except Exception as e:
            return Response({"error": str(e)}, status=500)
        
    return Response(serializer.errors, status=500)





##################### Climate Weather ########################

@api_view(["POST"])
def today_climate_conditions(request):

    serializer = ClimateSerializer(data=request.data)

    if serializer.is_valid():

        params = serializer.data
        url = "https://climate-api.open-meteo.com/v1/climate"

        try:

            response = requests.get(url, params=params).json()

            country_city = Worldcities.objects.filter(lat=params["latitude"], lng=params["longitude"]).first()

            if not country_city:
                return Response({"message": "No country found for given coordinates"})

            response["country"] = country_city.country
            response["city"] = country_city.city

            return Response(response.json(), status=200)
            
        except Exception as e:
            raise Response({"error": str(e)}, status=500)
    
    return Response(serializer.errors, status=400)




####################### Flood Information ##################

@api_view(["POST"])
def flood_information(request):

    serializer = FloodRequestSerializer(data=request.data)

    if serializer.is_valid():

        url = "https://flood-api.open-meteo.com/v1/flood"
        params = serializer.data

        try:
            
            response = requests.get(url, params=params)

            country_city = Worldcities.objects.filter(lat=params["latitude"], lng=params["longitude"]).first()

            if not country_city:
                return Response({"message": "No country found for given coordinates"})

            response["country"] = country_city.country
            response["city"] = country_city.city

            return Response(response.json(), status=200)
    
        except Exception as e:
            return Response({"error": str(e)}, status=500)
        
    return Response(serializer.errors, status=400)


from django.http import JsonResponse
from django.http import HttpResponse
from . import weather_api



def index(request):
    return JsonResponse({"message": "Welcome to the API index!"})

def weather(request):
    try: 
        response = weather_api.fetch_weather()
        return HttpResponse(response['data'])
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
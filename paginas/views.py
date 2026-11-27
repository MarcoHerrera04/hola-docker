from django.http import HttpResponse

# Create your views here.
def vista_inicio(request):
    return HttpResponse("¡Hola desde Docker!")
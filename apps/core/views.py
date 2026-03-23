from django.shortcuts import render
from .models import Professional, skill

# Create your views here.
def index(request):
    data = {
        'profesional':'Jurgen Beroiza',
        'profesion': 'Desarrollador de Software',
        'descripcion': 'Apasionado por la tecnología y el desarrollo de soluciones innovadoras.'
    }
    context = {
        "data" : data
    }
    return render(request, 'core/inicio.html', context)

def nosotros(request):
    # professional = {
    #     'name': 'Jurgen',
    #     'last_name': 'Beroiza',
    #     'age': 41,
    #     'nacionality': 'Chileno',
    #     'frelance': True,
    #     'adress': 'direccion prueba',
    #     'phone': '123456789',
    #     'email': 'prueba@prueba.com',
    #     'lenguages': 'Español',
    # }
    # 1. Obtenemos el registro del profesional de la Base de Datos
    professional_obj = Professional.objects.first()

    # 3. Obtenemos TODOS los skills de la Base de Datos
    skills_query = skill.objects.all()
   
    experience = {
        'years_experience': 5,
        'happy_clients': 5,
        'projects': 10,
        'awards': 5
    }

    # skills = [
    #     {'nombre':'HTML', 'porcentaje': 90},
    #     {'nombre':'JavaScript', 'porcentaje': 80},
    #     {'nombre':'CSS', 'porcentaje': 70},
    #     {'nombre':'PHP', 'porcentaje': 40},
    #     {'nombre':'WordPress', 'porcentaje': 30},
    #     {'nombre':'Jquery', 'porcentaje': 40},
    #     {'nombre':'Vue.js', 'porcentaje': 80},
    #     {'nombre':'React', 'porcentaje': 75},
    # ]
    
    context = {
        'professional': professional_obj,
        'experience': experience,
        'skills': skills_query
    }
    return render(request, 'core/nosotros.html', context)

def portafolio(request):
    return render(request, 'core/portafolio.html')

def contacto(request):
    # Traemos al profesional de la BD
    professional_obj = Professional.objects.first() 
    
    context = {
        'professional': professional_obj # Lo enviamos al template
    }
    return render(request, 'core/contacto.html', context)


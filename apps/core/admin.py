from django.contrib import admin
from .models import Professional, skill

# Register your models here.

@admin.register(Professional)
class ProfessionalAdmin(admin.ModelAdmin):
    list_display = ('name', 'last_name', 'email') # Esto hace que se vea bonito en la lista del admin

@admin.register(skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'porcentaje')
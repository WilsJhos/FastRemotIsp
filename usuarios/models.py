from django.contrib.auth.models import AbstractUser 
from django.db import models 

class UsuarioPersonalizado(AbstractUser): 
    ROLES = [ 
        ("admin", "Administrador de Red"), 
        ("soporte", "Técnico de Soporte"), 
        ("campo", "Técnico de Campo"), 
    ] 
    rol = models.CharField(max_length=20, choices=ROLES, default="soporte") 
    telefono = models.CharField(max_length=15, blank=True) 

    class Meta: 
        verbose_name = "Usuario" 
        verbose_name_plural = "Usuarios"

    def __str__(self):
        return f"{self.username} - {self.get_rol_display()}"
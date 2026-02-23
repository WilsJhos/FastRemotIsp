from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Esto busca usuarios/urls.py
    path('', include('usuarios.urls')),  
    
    # Esto busca tareas/urls.py (el que acabas de crear)
    path('tareas/', include('tareas.urls')), 
    
    # Esto busca equipos/urls.py (el que acabas de crear)
    path('equipos/', include('equipos.urls')), 
]
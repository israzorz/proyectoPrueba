from django.contrib import admin
from django.urls import path, include
from prueba import views as prueba_views
from participacion import views as participacion_views

urlpatterns = [
    path('admin/', admin.site.urls),

    
    path('tabla/', prueba_views.tabla_multiplicacion),  
    path('saludo/', prueba_views.saludo),
    path('saludo-usuario/', prueba_views.info_usuario),
    path('saludov2/<str:nombre>/<int:edad>', prueba_views.saludo_mejorado),
    path('saludo2/', prueba_views.saludo2, name='saludo2'),
    path('informacion/', prueba_views.info, name='informacion'),
    path('nuevo_saludo/<str:nombre>/<int:edad>', prueba_views.nuevo_saludo, name='nuevo_saludo'),
    path('tabla_multi/<int:num>', prueba_views.tabla_producto, name='tabla_multi'),
    path('formulario/', prueba_views.formulario_cliente, name='formulario_cliente'),
    path('nuevo/', prueba_views.crear_cliente, name='crear_cliente'),
    path('participacionTest/', prueba_views.participacionTest, name='participacionTest'),
#path de participacion
    path('participacion/', participacion_views.participacion, name='participacion'),
#añade el urls recien creado en la appVentas
    path('', include ('appVentas.urls') ),

]

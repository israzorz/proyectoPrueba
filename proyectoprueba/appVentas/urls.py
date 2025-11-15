from django.contrib import admin
from django.urls import path
from appVentas import views

urlpatterns = [

    path('admin/', admin.site.urls),

    # Página principal
    path('', views.inicio, name='inicio'),

    # Login/Logout
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('clientes/', views.listar_clientes, name='listar_clientes'),
    path("nuevo_cliente/", views.crear_cliente, name="crear_cliente"),
    path("eliminar_cliente/<int:id>/", views.eliminar_cliente, name="eliminar_cliente"),
    path("actualizar_cliente/<int:id>/", views.actualizar_cliente, name="actualizar_cliente"),


    path('tiendas/', views.listar_tiendas, name='listar_tiendas'),
    path("nueva_tienda/", views.crear_tienda, name="crear_tienda"),
    path("eliminar_tienda/<int:id>/", views.eliminar_tienda, name="eliminar_tienda"),
    path("actualizar_tienda/<int:id>/", views.actualizar_tienda, name="actualizar_tienda"),


    path('compras/', views.listar_compras, name='listar_compras'),
    path("nueva_compra/", views.crear_compra, name="crear_compra"),
    path("eliminar_compra/<int:id>/", views.eliminar_compra, name="eliminar_compra"),
    path("actualizar_compra/<int:id>/", views.actualizar_compra, name="actualizar_compra"),
]

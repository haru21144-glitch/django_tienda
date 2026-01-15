from django.urls import path
from .views import (
    lista_productos,
    crear_productos,
    editar_productos,
    eliminar_productos,
    crear_categorias
)

urlpatterns = [
    path("categorias/crear/", crear_categorias, name="crear_categorias"),
    path("productos/", lista_productos, name="lista_productos"),
    path("productos/crear/", crear_productos, name="crear_productos"),
    path("productos/<int:producto_id>/editar/", editar_productos, name="editar_productos"),
    path("productos/<int:producto_id>/eliminar/", eliminar_productos, name="eliminar_productos"),
]

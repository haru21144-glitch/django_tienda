from django.shortcuts import render, redirect
from .models import Producto, Categoria, DetalleProducto
from .forms import ProductoForm, CategoriaForm


def crear_categorias(request):
    """
    Permite crear una nueva categoría mediante un formulario HTML.
    La creación se realiza a través de una petición POST, la cual envía los datos ingresados al servidor para ser almacenados.
    """
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("lista_productos")
    else:
        form = CategoriaForm()

    return render(
        request,
        "catalogo/crear_categorias.html",
        {"form": form}
    )

def lista_productos(request):
    """
    Esta función muestra el listado de productos y permite buscar por nombre y filtrar por categoría
    utilizando parámetros GET.
    """
    buscar = request.GET.get("buscar", "")
    categoria_id = request.GET.get("categoria", "")

    productos = Producto.objects.select_related(
        "categoria"
    ).prefetch_related("detalles")

    if buscar:
        productos = productos.filter(nombre__icontains=buscar)

    if categoria_id:
        productos = productos.filter(categoria_id=categoria_id)

    categorias = Categoria.objects.all()

    return render(
        request,
        "catalogo/lista_productos.html",
        {
            "productos": productos,
            "categorias": categorias,
            "buscar": buscar,
            "categoria_id": categoria_id,
        }
    )


def crear_productos(request):
    """
    Esta función permite crear un nuevo producto mediante un formulario HTML y guarda los detalles del producto.
    """
    if request.method == "POST":
        form = ProductoForm(request.POST)
        if form.is_valid():
            producto = form.save()

            claves = request.POST.getlist("clave[]")
            valores = request.POST.getlist("valor[]")

            for clave, valor in zip(claves, valores):
                if clave and valor:
                    DetalleProducto.objects.create(
                        producto=producto,
                        clave=clave,
                        valor=valor
                    )

            return redirect("lista_productos")
    else:
        form = ProductoForm()

    return render(
        request,
        "catalogo/crear_productos.html",
        {"form": form}
    )


def editar_productos(request, producto_id):
    """
    Esta función permite editar un producto existente. Además, al buscar el producto por su ID se
    muestra un formulario con los datos del producto para así poder modificar los detalles si es el caso. 
    """
    try:
        producto = Producto.objects.get(id=producto_id)
    except Producto.DoesNotExist:
        return redirect("lista_productos")

    if request.method == "POST":
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            return redirect("lista_productos")
    else:
        form = ProductoForm(instance=producto)

    return render(
        request,
        "catalogo/editar_productos.html",
        {"form": form, "producto": producto}
    )


def eliminar_productos(request, producto_id):
    """
    Esta función elimina un producto ya existente.
    Al realizar la eliminación del producto se utiliza 
    una petición POST, la cual es una solicitud que el navegador envía al servidor
    para enviar datos y ejecutar una acción. 
    """
    try:
        producto = Producto.objects.get(id=producto_id)
    except Producto.DoesNotExist:
        return redirect("lista_productos")

    if request.method == "POST":
        producto.delete()

    return redirect("lista_productos")

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Cliente, Tienda, Compra
from .forms import ClienteForm, TiendaForm, CompraForm

# ----------- PÁGINA PRINCIPAL -----------
@login_required
def inicio(request):
    return render(request, 'inicio.html')

# ----------- LOGIN / LOGOUT -----------
def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('inicio')
        else:
            error = "Usuario o contraseña incorrectos"
            return render(request, 'login.html', {'error': error})
    return render(request, 'login.html')

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')

# ----------- DECORADORES DE PERMISOS -----------
def es_admin(user):
    return user.is_superuser  # solo admin puede crear/eliminar

def es_ru(user):
    return not user.is_superuser  # segundo usuario (solo RU)

# ----------- CLIENTES -----------
@login_required
def listar_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'listar_clientes.html', {'clientes': clientes})

@login_required
@user_passes_test(es_admin)
def crear_cliente(request):
    if request.method == "POST":
        form = ClienteForm(request.POST)
        if form.is_valid():
            Cliente.objects.create(
                nombre=form.cleaned_data['nombre'],
                email=form.cleaned_data['correo']
            )
            return redirect('listar_clientes')
    else:
        form = ClienteForm()
    return render(request, 'nuevo_cliente.html', {'form': form})

@login_required
@user_passes_test(lambda u: True)  # ambos pueden actualizar
def actualizar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id_cliente=id)
    if request.method == "POST":
        form = ClienteForm(request.POST)
        if form.is_valid():
            cliente.nombre = form.cleaned_data['nombre']
            cliente.email = form.cleaned_data['correo']
            cliente.save()
            return redirect('listar_clientes')
    else:
        form = ClienteForm(initial={'nombre': cliente.nombre, 'correo': cliente.email})
    return render(request, 'actualizar_cliente.html', {'form': form, 'cliente': cliente})

@login_required
@user_passes_test(es_admin)
def eliminar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id_cliente=id)
    cliente.delete()
    return redirect('listar_clientes')

# ----------- TIENDAS -----------
@login_required
def listar_tiendas(request):
    tiendas = Tienda.objects.all()
    return render(request, 'listar_tiendas.html', {'tiendas': tiendas})

@login_required
@user_passes_test(es_admin)
def crear_tienda(request):
    if request.method == "POST":
        form = TiendaForm(request.POST)
        if form.is_valid():
            Tienda.objects.create(
                nombre=form.cleaned_data['nombre'],
                direccion=form.cleaned_data['direccion']
            )
            return redirect('listar_tiendas')
    else:
        form = TiendaForm()
    return render(request, 'nueva_tienda.html', {'form': form})

@login_required
@user_passes_test(lambda u: True)
def actualizar_tienda(request, id):
    tienda = get_object_or_404(Tienda, id_tienda=id)
    if request.method == "POST":
        form = TiendaForm(request.POST)
        if form.is_valid():
            tienda.nombre = form.cleaned_data['nombre']
            tienda.direccion = form.cleaned_data['direccion']
            tienda.save()
            return redirect('listar_tiendas')
    else:
        form = TiendaForm(initial={'nombre': tienda.nombre, 'direccion': tienda.direccion})
    return render(request, 'actualizar_tienda.html', {'form': form, 'tienda': tienda})

@login_required
@user_passes_test(es_admin)
def eliminar_tienda(request, id):
    tienda = get_object_or_404(Tienda, id_tienda=id)
    tienda.delete()
    return redirect('listar_tiendas')

# ----------- COMPRAS -----------
@login_required
def listar_compras(request):
    compras = Compra.objects.all()
    return render(request, 'listar_compras.html', {'compras': compras})

@login_required
@user_passes_test(es_admin)
def crear_compra(request):
    if request.method == "POST":
        form = CompraForm(request.POST)
        if form.is_valid():
            Compra.objects.create(
                fecha=form.cleaned_data['fecha'],
                monto=form.cleaned_data['monto'],
                cliente=form.cleaned_data['cliente'],
                tienda=form.cleaned_data['tienda'],
            )
            return redirect('listar_compras')
    else:
        form = CompraForm()
    return render(request, 'nueva_compra.html', {'form': form})

@login_required
@user_passes_test(lambda u: True)
def actualizar_compra(request, id):
    compra = get_object_or_404(Compra, id_compra=id)
    if request.method == "POST":
        form = CompraForm(request.POST)
        if form.is_valid():
            compra.fecha = form.cleaned_data['fecha']
            compra.monto = form.cleaned_data['monto']
            compra.cliente = form.cleaned_data['cliente']
            compra.tienda = form.cleaned_data['tienda']
            compra.save()
            return redirect('listar_compras')
    else:
        form = CompraForm(initial={
            'fecha': compra.fecha,
            'monto': compra.monto,
            'cliente': compra.cliente,
            'tienda': compra.tienda,
        })
    return render(request, 'actualizar_compra.html', {'form': form, 'compra': compra})

@login_required
@user_passes_test(es_admin)
def eliminar_compra(request, id):
    compra = get_object_or_404(Compra, id_compra=id)
    compra.delete()
    return redirect('listar_compras')

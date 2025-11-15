from django.shortcuts import render, HttpResponse # type: ignore
from datetime import datetime
from .forms import ClienteForm 

# Create your views here.
def saludo(request):
    return HttpResponse("Hola mundo les saluda django")

def info_usuario(request):
    nombre = "Alan Brito"
    edad = 25
    return HttpResponse(f"Hola soy {nombre} mi edad {edad}")

def saludo_mejorado(request, nombre, edad):
    return HttpResponse(f"Hola soy {nombre} mi edad {edad}")

def tabla_multiplicacion(request):
    num = 5
    resultado =""
    for i in range(1,11):
        resultado+=f"{num}x{i}={num*i}<br>"
    return HttpResponse(resultado)

def saludo2(request):
    datos = {
        'nombre': 'Alan Brito',
        'edad': 25
    }
    return render(request, 'saludo.html', datos)

def info(request):
    return render(request, 'informacion.html')

def nuevo_saludo(request, nombre, edad):
    return render(request, 'nuevo_saludo.html', {'nombre':nombre, 'edad':edad})

def tabla_producto(request, num):
    lista = []
    for i in range (1,11):
        #res = f"<tr> <td>{num}*{i}</td> <td>=</td> <td>{num*i}</td> </tr>"
        #lista.append(res)
        lista.append({'i':i, 'res':i*num})
    return render(request, 'tabla_multiplicacion.html', {'lista':lista, 'num':num})    

def formulario_cliente(request):
    datos=None
    if request.method == "POST":
        nombre=request.POST.get('nombre')
        correo=request.POST.get('correo')
        anioNac=request.POST.get('anioNac')
        edad=datetime.now().year-int(anioNac)
        pais=request.POST.get('pais')
        datos={
            'nombre':nombre,
            'correo':correo,
            'anioNac':anioNac,
            'edad':edad,
            'pais':pais,
        }
    return render(request, 'formulariotest.html', {'datos': datos})
    
def crear_cliente(request):
    if request.method == "POST":
        form = ClienteForm(request.POST)
        if form.is_valid():
            datos = form.cleaned_data 
            return render(request, 'cliente_exito.html', {'datos': datos})
    else:
        inicial={
            'nombre':"",
            'correo':"",
            'anioNac':"",
        }
        form=ClienteForm(initial=inicial)
        return render(request, 'cliente_form.html',{'form':form})

from django.shortcuts import render

def participacionTest(request):
    datos = None
    error = None
    nombres = ['Israel Perez', 'Magdalena Luque', 'Hola4', 'Hola3', 'Hola2']

    if request.method == "POST":
        nombreEquipo = request.POST.get('nombreEquipo', '').strip()
        nombreJefe = request.POST.get('nombreJefe', '').strip()
        membresia_raw = request.POST.get('membresia', '').strip()
        cantidad_raw = request.POST.get('cantidad', '').strip()

        cantidad = int(cantidad_raw) if cantidad_raw != '' else len(nombres)
        datos = {
            'nombreEquipo': nombreEquipo,
            'nombreJefe': nombreJefe,
            'membresia': membresia_raw,
            'cantidad': cantidad_raw,
        }

    return render(request, 'formulario2.html', {
        'nombres': nombres,
        'datos': datos,
        'error': error,})

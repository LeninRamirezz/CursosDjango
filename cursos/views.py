from django.shortcuts import render
from .models import Curso
from django.shortcuts import render, get_object_or_404, redirect


# Create your views here.
def Cursos (request):
    cursos=Curso.objects.all() 
    return render(request, "cursos/cursos.html",{'cursos':cursos})

def editar_curso(request, id):
    curso = get_object_or_404(Curso, pk=id)

    if request.method == 'POST':
        curso.nombre = request.POST['nombre']
        curso.descripcion = request.POST['descripcion']
        curso.duracion = request.POST['duracion']
        curso.modalidad = request.POST['modalidad']
        curso.nivel = request.POST['nivel']
        if 'imagen' in request.FILES:
            curso.imagen = request.FILES['imagen']
        curso.save()
        return redirect('cursos') 

    return render(request, 'cursos/editarCurso.html', {'curso': curso})

def eliminar_curso(request, id):
    curso = get_object_or_404(Curso, pk=id)

    if request.method == 'POST':
        curso.delete()
        return redirect('cursos')

    return render(request, 'cursos/confirmarEliminacion.html', {'curso': curso})

def crear_curso(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        descripcion = request.POST['descripcion']
        duracion = request.POST['duracion']
        modalidad = request.POST['modalidad']
        nivel = request.POST['nivel']
        imagen = request.FILES.get('imagen')

        curso = Curso(
            nombre=nombre,
            descripcion=descripcion,
            duracion=duracion,
            modalidad=modalidad,
            nivel=nivel,
            imagen=imagen
        )
        curso.save()
        return redirect('cursos')

    return render(request, 'cursos/crearCursos.html')
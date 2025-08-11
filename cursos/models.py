from django.db import models
from ckeditor.fields import RichTextField

class Curso(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    duracion = models.IntegerField(help_text="Duración en horas")
    modalidad = models.CharField(max_length=50, choices=[('Presencial', 'Presencial'), ('Virtual', 'Virtual')])
    nivel = models.CharField(max_length=50)
    imagen = models.ImageField(upload_to='cursos/')
    creado_en = models.DateTimeField(auto_now_add=True)

   
    class Meta:
        ordering = ['creado_en']
        verbose_name = "Curso"
        verbose_name_plural = "Cursos"

    def __str__(self):
        return self.nombre
    
class Actividad(models.Model):
    id = models.AutoField(primary_key=True, verbose_name="Clave")
    nombre_curso = models.ForeignKey(Curso,on_delete=models.CASCADE,verbose_name="Nombre curso")
    created = models.DateTimeField(auto_now_add=True,verbose_name="Registrado")
    descripcion = RichTextField(verbose_name="Descripcion")

    class Meta:
            verbose_name = "Actividad"
            verbose_name_plural = "Actividad"
            ordering = ["-created"]

    def _str_(self):
        return self.nombre_curso    
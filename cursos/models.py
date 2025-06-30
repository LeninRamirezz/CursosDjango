from django.db import models

class Curso(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    duracion = models.IntegerField(help_text="Duración en horas")
    modalidad = models.CharField(max_length=50, choices=[('Presencial', 'Presencial'), ('Virtual', 'Virtual')])
    nivel = models.CharField(max_length=50)
    imagen = models.ImageField(upload_to='cursos/')
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre

    class Meta:
        ordering = ['creado_en']
        verbose_name = "Curso"
        verbose_name_plural = "Cursos"

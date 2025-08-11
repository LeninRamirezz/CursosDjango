from django.contrib import admin
from .models import Curso
from .models import Actividad
from django.contrib import admin


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    readonly_fields=('created','updated')  
    list_display = ('nombre', 'nivel', 'modalidad', 'duracion', 'creado_en')
    list_filter = ('modalidad', 'nivel')
    search_fields = ('nombre', 'descripcion')
    date_hierarchy = 'creado_en'
    ordering = ['creado_en']
    fieldsets = (
        ('Información general', {
            'fields': ('nombre', 'descripcion', 'imagen')
        }),
        ('Detalles del curso', {
            'fields': ('duracion', 'modalidad', 'nivel')
        }),
        ('Metadatos', {
            'fields': ('creado_en',),
            'classes': ('collapse',),
        }),
    )
    readonly_fields = ('creado_en',)


    def get_model_perms(self, request):
        perms = super().get_model_perms(request)
        # Personalizamos para que la app se muestre como "CONVOCATORIAS"
        perms['view'] = True
        return perms

class comentario(admin.ModelAdmin):
    list_display = ('id','descripcion')
    search_fields = ('id','created')
    date_hierarchy = 'created'
    readonly_fields = ('created','id')
admin.site.register(Actividad,comentario)
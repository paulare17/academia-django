from django.urls import path, include
from django.http import HttpResponse
from rest_framework.routers import DefaultRouter
from .views import (
    ProfesorViewSet, AlumnoViewSet, AsignaturaViewSet, GrupoViewSet,
    MatriculaViewSet, SesionClaseViewSet, NotaViewSet
)

def index(request):
    return HttpResponse("<h1>Academia Api </h1> <p><a href='/admin/'>Admin</a> | <a href='/api/'>API</a></p>")
router = DefaultRouter()
router.register(r"profesores", ProfesorViewSet)
router.register(r"alumnos", AlumnoViewSet)
router.register(r"asignaturas", AsignaturaViewSet)
router.register(r"grupos", GrupoViewSet)
router.register(r"matriculas", MatriculaViewSet)
router.register(r"sesiones", SesionClaseViewSet)
router.register(r"notas", NotaViewSet)
urlpatterns = [
    path("api/", include(router.urls)),
    path('', index, name='index'),
]

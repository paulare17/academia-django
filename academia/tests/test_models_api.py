import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from academia.models import Alumno, Asignatura, Matricula
@pytest.mark.django_db
def test_crea_alumno():
    a = Alumno.objects.create(nombre="Test", email="t@t.test", dni="ALUX")
    assert a.pk is not None
@pytest.mark.django_db
def test_api_list_asignaturas(admin_client):
    client = APIClient()
    client.login(username="admin", password="admin") # usa tu superusuario real
    url = "/api/asignaturas/"
    resp = client.get(url)
    assert resp.status_code == 200
    
@pytest.mark.django_db
def test_unicidad_matricula(alumno_factory, asignatura_factory, profesor_factory,
grupo_factory):
    alu = alumno_factory()
    asig = asignatura_factory()
    prof = profesor_factory()
    grp = grupo_factory()

Matricula.objects.create(alumno=alu, asignatura=asig, profesor=prof, grupo=grp,
anyo_academico="2025-2026")
with pytest.raises(Exception):
    Matricula.objects.create(alumno=alu, asignatura=asig, profesor=prof, grupo=grp,
anyo_academico="2025-2026")

@pytest.mark.django_db
def test_api_list_profesores():
    client = APIClient()
    url = "/api/profesores/"
    resp = client.get(url)
    assert resp.status_code == 200

@pytest.mark.django_db
def test_api_detail_profesor():
    client = APIClient()
    # Necesitarás crear un profesor primero
    url = "/api/profesores/1/"
    resp = client.get(url)
    assert resp.status_code == 200

@pytest.mark.django_db
def test_api_list_alumnos():
    client = APIClient()
    url = "/api/alumnos/"
    resp = client.get(url)
    assert resp.status_code == 200

@pytest.mark.django_db
def test_api_list_grupos_por_curso():
    client = APIClient()
    url = "/api/grupos/?curso=1"
    resp = client.get(url)
    assert resp.status_code == 200

@pytest.mark.django_db
def test_api_list_matriculas_filtradas():
    client = APIClient()
    url = "/api/matriculas/?alumno=1&anyo_academico=2025-2026"
    resp = client.get(url)
    assert resp.status_code == 200

@pytest.mark.django_db
def test_api_list_notas_por_evaluacion():
    client = APIClient()
    url = "/api/notas/?evaluacion=Parcial1"
    resp = client.get(url)
    assert resp.status_code == 200

@pytest.mark.django_db
def test_api_list_sesiones_por_fecha():
    client = APIClient()
    url = "/api/sesiones/?fecha=2025-10-01"
    resp = client.get(url)
    assert resp.status_code == 200

@pytest.mark.django_db
def test_readonly_for_non_staff():
    client = APIClient()
    # Test que usuarios no-staff solo pueden hacer GET
    url = "/api/alumnos/"
    resp = client.post(url, {})
    assert resp.status_code in [401, 403]  # No autorizado

@pytest.mark.django_db
def test_staff_can_write(admin_client):
    client = APIClient()
    client.login(username="admin", password="admin")
    url = "/api/alumnos/"
    data = {"nombre": "Test", "email": "test@test.com", "dni": "12345"}
    resp = client.post(url, data)
    assert resp.status_code in [200, 201]  # Creado exitosamente
import pytest
import sys
import os

# Agregar el directorio padre al path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app

@pytest.fixture
def client():
    """Fixture para crear cliente de prueba"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_status(client):
    """Test que la página principal responde correctamente"""
    response = client.get('/')
    assert response.status_code == 200

def test_home_content(client):
    """Test que el contenido incluye el nombre esperado"""
    response = client.get('/')
    assert b'Jimmy Espinoza' in response.data

def test_html_structure(client):
    """Test que la estructura HTML es correcta"""
    response = client.get('/')
    data = response.data.decode('utf-8')
    assert '<html lang="es">' in data
    assert '<title>Jimmy Espinoza</title>' in data
    assert 'container' in data
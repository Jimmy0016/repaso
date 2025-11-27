import unittest
import sys
import os

# Agregar el directorio padre al path para importar app
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app

class TestApp(unittest.TestCase):
    
    def setUp(self):
        """Configurar el cliente de prueba antes de cada test"""
        self.app = app.test_client()
        self.app.testing = True
    
    def test_home_route_status(self):
        """Probar que la ruta principal responde con status 200"""
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
    
    def test_home_route_content(self):
        """Probar que la ruta principal contiene el contenido esperado"""
        response = self.app.get('/')
        self.assertIn(b'Jimmy Espinoza', response.data)
        self.assertIn(b'<!DOCTYPE html>', response.data)
    
    def test_home_route_html_structure(self):
        """Probar que la respuesta tiene estructura HTML válida"""
        response = self.app.get('/')
        data = response.data.decode('utf-8')
        self.assertIn('<html lang="es">', data)
        self.assertIn('<title>Jimmy Espinoza</title>', data)
        self.assertIn('<h1>Jimmy Espinoza</h1>', data)
    
    def test_home_route_css_styles(self):
        """Probar que los estilos CSS están incluidos"""
        response = self.app.get('/')
        data = response.data.decode('utf-8')
        self.assertIn('<style>', data)
        self.assertIn('font-family: Arial, sans-serif;', data)

if __name__ == '__main__':
    unittest.main()
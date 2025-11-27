#!/usr/bin/env python3
"""
Script para ejecutar todos los tests de la aplicación
"""
import subprocess
import sys
import os

def run_unittest():
    """Ejecutar tests con unittest"""
    print("=== Ejecutando tests con unittest ===")
    try:
        result = subprocess.run([
            sys.executable, '-m', 'unittest', 
            'discover', '-s', 'tests', '-p', 'test_app.py', '-v'
        ], cwd=os.path.dirname(os.path.abspath(__file__)))
        return result.returncode == 0
    except Exception as e:
        print(f"Error ejecutando unittest: {e}")
        return False

def run_pytest():
    """Ejecutar tests con pytest"""
    print("\n=== Ejecutando tests con pytest ===")
    try:
        result = subprocess.run([
            sys.executable, '-m', 'pytest', 
            'tests/test_app_pytest.py', '-v'
        ], cwd=os.path.dirname(os.path.abspath(__file__)))
        return result.returncode == 0
    except Exception as e:
        print(f"Error ejecutando pytest: {e}")
        return False

if __name__ == '__main__':
    print("Iniciando tests para la aplicación Flask...")
    
    unittest_success = run_unittest()
    pytest_success = run_pytest()
    
    print(f"\n=== Resumen ===")
    print(f"Unittest: {'✓ PASÓ' if unittest_success else '✗ FALLÓ'}")
    print(f"Pytest: {'✓ PASÓ' if pytest_success else '✗ FALLÓ'}")
    
    if unittest_success and pytest_success:
        print("¡Todos los tests pasaron exitosamente!")
        sys.exit(0)
    else:
        print("Algunos tests fallaron.")
        sys.exit(1)
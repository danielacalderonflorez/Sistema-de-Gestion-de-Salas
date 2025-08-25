import unittest
from unittest.mock import patch, MagicMock
from flask import Flask
from utils.app import *

def registrar_salas(nombre_sala, cantidad_personas):
    pass

def obtener_salas_creadas():
    pass

# La función que queremos probar
def crear_salas():
    from flask import request, redirect, url_for
    if request.method == "POST":
        nombre_sala = request.form["nombre_sala"]
        cantidad_personas = request.form["cantidad_personas"]
        registrar_salas(nombre_sala, cantidad_personas)
        print("la sala se ha registrado")
        salas = obtener_salas_creadas()
        return redirect(url_for("ver_las_salas_registradas"))

class TestCrearSalas(unittest.TestCase):
    
    def setUp(self):
        self.app = Flask(__name__)
        self.app.config['TESTING'] = True
        
        self.ctx = self.app.test_request_context()
        self.ctx.push()
        
    def tearDown(self):
        self.ctx.pop()
    
    @patch('__main__.registrar_salas')
    @patch('__main__.obtener_salas_creadas')
    @patch('__main__.redirect')
    @patch('__main__.url_for')
    @patch('builtins.print')
    @patch('flask.request')
    def test_crear_salas_exitoso(self, mock_request, mock_print, mock_url_for, 
                                 mock_redirect, mock_obtener_salas, mock_registrar):
        nombre_sala_test = "Sala de Conferencias A"
        cantidad_personas_test = "30"
        salas_test = [
            {"id": 1, "nombre": "Sala de Conferencias A", "capacidad": 30},
            {"id": 2, "nombre": "Sala de Reuniones B", "capacidad": 15}
        ]
        
        mock_request.method = "POST"
        mock_request.form = {
            "nombre_sala": nombre_sala_test,
            "cantidad_personas": cantidad_personas_test
        }
        mock_obtener_salas.return_value = salas_test
        mock_url_for.return_value = "/salas"
        mock_redirect.return_value = "Redireccionado a lista de salas"
        
        resultado = crear_salas()
        
        mock_registrar.assert_called_once_with(nombre_sala_test, cantidad_personas_test)
        
        mock_print.assert_called_once_with("la sala se ha registrado")
        
        mock_obtener_salas.assert_called_once()
        
        mock_url_for.assert_called_once_with("ver_las_salas_registradas")
        
        mock_redirect.assert_called_once_with("/salas")
        
        self.assertEqual(resultado, "Redireccionado a lista de salas")
    
    @patch('flask.request')
    def test_crear_salas_metodo_no_post(self, mock_request):
        mock_request.method = "GET"
        
        resultado = crear_salas()
        
        self.assertIsNone(resultado)
    
    @patch('__main__.registrar_salas')
    @patch('__main__.obtener_salas_creadas')
    @patch('__main__.redirect')
    @patch('__main__.url_for')
    @patch('builtins.print')
    @patch('flask.request')
    def test_crear_salas_campos_vacios(self, mock_request, mock_print, mock_url_for, 
                                      mock_redirect, mock_obtener_salas, mock_registrar):
        nombre_sala_test = ""
        cantidad_personas_test = ""
        
        mock_request.method = "POST"
        mock_request.form = {
            "nombre_sala": nombre_sala_test,
            "cantidad_personas": cantidad_personas_test
        }
        mock_url_for.return_value = "/salas"
        mock_redirect.return_value = "Redireccionado a lista de salas"
        
        resultado = crear_salas()
        
        mock_registrar.assert_called_once_with(nombre_sala_test, cantidad_personas_test)
        mock_print.assert_called_once_with("la sala se ha registrado")
        mock_obtener_salas.assert_called_once()
        mock_url_for.assert_called_once_with("ver_las_salas_registradas")
        mock_redirect.assert_called_once_with("/salas")
        self.assertEqual(resultado, "Redireccionado a lista de salas")

if __name__ == '__main__':
    unittest.main()
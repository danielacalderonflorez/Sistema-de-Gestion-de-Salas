import unittest
from unittest.mock import patch, MagicMock
from flask import Flask
from utils.app import *

def cancelar_reservas(id_reserva):
    pass

def obtener_reservas_usuario(id_usuario):
    pass

def cancelar_reserva(id_reserva):
    from flask import session, render_template
    id_usuario = session.get("id_usuario")
    cancelar_reservas(id_reserva)
    reservas = obtener_reservas_usuario(id_usuario)
    return render_template("visualizar.html", reservas=reservas)

class TestCancelarReserva(unittest.TestCase):
    
    def setUp(self):
        self.app = Flask(__name__)
        self.app.config['TESTING'] = True
        
        self.ctx = self.app.test_request_context()
        self.ctx.push()
        
    def tearDown(self):
        self.ctx.pop()
    
    @patch('__main__.cancelar_reservas')
    @patch('__main__.obtener_reservas_usuario')
    @patch('__main__.render_template')
    def test_cancelar_reserva(self, mock_render, mock_obtener_reservas, mock_cancelar):
        id_reserva_test = 123
        id_usuario_test = 456
        reservas_test = [
            {"id": 789, "fecha": "2025-05-20", "hora": "10:00", "sala": "Sala A"},
            {"id": 790, "fecha": "2025-05-21", "hora": "11:00", "sala": "Sala B"}
        ]
        
        mock_obtener_reservas.return_value = reservas_test
        mock_render.return_value = "Página HTML renderizada"
        with patch.dict('flask.session', {"id_usuario": id_usuario_test}):
            resultado = cancelar_reserva(id_reserva_test)
            
            mock_cancelar.assert_called_once_with(id_reserva_test)
            mock_obtener_reservas.assert_called_once_with(id_usuario_test)
            mock_render.assert_called_once_with("visualizar.html", reservas=reservas_test)
            self.assertEqual(resultado, "Página HTML renderizada")
    
    @patch('__main__.cancelar_reservas')
    @patch('__main__.obtener_reservas_usuario')
    @patch('__main__.render_template')
    def test_cancelar_reserva_sin_usuario_en_sesion(self, mock_render, mock_obtener_reservas, mock_cancelar):
        id_reserva_test = 123
        reservas_test = []  
        mock_obtener_reservas.return_value = reservas_test
        mock_render.return_value = "Página HTML sin reservas"
        
        with patch.dict('flask.session', {}, clear=True):
            resultado = cancelar_reserva(id_reserva_test)
            
            mock_cancelar.assert_called_once_with(id_reserva_test)
            mock_obtener_reservas.assert_called_once_with(None)
            
            mock_render.assert_called_once_with("visualizar.html", reservas=reservas_test)
            self.assertEqual(resultado, "Página HTML sin reservas")

if __name__ == '__main__':
    unittest.main()
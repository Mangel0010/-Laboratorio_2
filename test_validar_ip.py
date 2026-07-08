import unittest
from validar_ip import es_ip_valida

class TestValidarIP(unittest.TestCase):

    def test_ip_valida_estandar(self):
        """Caso 1: Direcciones IP completamente válidas (Rango normal y límites)."""
        self.assertTrue(es_ip_valida("192.168.1.1"))
        self.assertTrue(es_ip_valida("0.0.0.0"))
        self.assertTrue(es_ip_valida("255.255.255.255"))
        self.assertTrue(es_ip_valida("10.0.0.1"))

    def test_ip_octeto_fuera_de_rango(self):
        """Caso 2: Direcciones IP con octetos mayores a 255 o negativos."""
        self.assertFalse(es_ip_valida("256.1.1.1"))
        self.assertFalse(es_ip_valida("192.168.1.300"))
        self.assertFalse(es_ip_valida("192.168.-1.1"))

    def test_ip_con_caracteres_no_numericos(self):
        """Caso 3: Direcciones IP que contienen letras o caracteres especiales."""
        self.assertFalse(es_ip_valida("192.168.1.abc"))
        self.assertFalse(es_ip_valida("192.xyz.1.1"))
        self.assertFalse(es_ip_valida("192.168.1.1a"))

    def test_ip_formato_incorrecto_partes(self):
        """Caso 4: Direcciones IP con más o menos de 4 octetos."""
        self.assertFalse(es_ip_valida("192.168.1"))       # 3 partes
        self.assertFalse(es_ip_valida("192.168.1.1.1"))   # 5 partes
        self.assertFalse(es_ip_valida("192.168..1"))      # Octeto vacío

    def test_ip_con_ceros_invalidos_izquierda(self):
        """Caso 5: Direcciones IP con ceros a la izquierda no permitidos."""
        self.assertFalse(es_ip_valida("192.168.01.1"))
        self.assertFalse(es_ip_valida("09.0.0.1"))

if __name__ == '__main__':
    unittest.main()
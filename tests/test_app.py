import unittest
from src.app import app

class InventoryApiTests(unittest.TestCase):
    # El cliente de pruebas de Flask permite probar rutas sin iniciar servidor.
    def setUp(self):
        self.client = app.test_client()

    def test_health_returns_ok(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data["status"], "ok")
        self.assertEqual(data["message"], "Sistema de inventario activo")

    def test_products_returns_two_products(self):
        response = self.client.get("/products")
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(len(data), 2)
        self.assertEqual(data[0]["name"], "Arroz")
        self.assertEqual(data[0]["stock"], 25)

    def test_home_is_available(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Inventario Express", response.data)

if __name__ == "__main__":
    unittest.main()

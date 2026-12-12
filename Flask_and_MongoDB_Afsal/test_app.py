import unittest
from unittest.mock import patch, MagicMock
from app import app


class FlaskAppTest(unittest.TestCase):
    def setUp(self):
        app.testing = True
        self.client = app.test_client()

    def test_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_api_route(self):
        response = self.client.get("/api")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Rahul", response.data)

    @patch("app.MongoClient")
    @patch.dict("os.environ", {"MONGO_URI": "mongodb://example"})
    def test_form_success(self, mock_client):
        collection = MagicMock()
        mock_client.return_value.__getitem__.return_value.__getitem__.return_value = collection

        response = self.client.post(
            "/submit",
            data={"name": "Afsal", "email": "afsal@example.com"}
        )

        self.assertEqual(response.status_code, 302)
        self.assertIn("/success", response.headers["Location"])
        collection.insert_one.assert_called_once()

    @patch.dict("os.environ", {}, clear=True)
    def test_form_without_connection_string(self):
        response = self.client.post(
            "/submit",
            data={"name": "Afsal", "email": "afsal@example.com"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"MongoDB connection is not set", response.data)


if __name__ == "__main__":
    unittest.main()

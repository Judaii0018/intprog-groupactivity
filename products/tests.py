from django.test import TestCase
from rest_framework.test import APIClient
from django.urls import reverse
from rest_framework import status

class ProductAPITest(TestCase):

    def setUp(self):
        self.client = APIClient()

    def test_create_product(self):
        url = reverse('product-list', kwargs={'version': 'v1'})

        data = {
            "name": "Laptop",
            "price": 50000,
            "stock": 10
        }

        response = self.client.post(url, data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
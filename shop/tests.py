from django.test import TestCase
from rest_framework import status

from rest_framework.test import APITestCase, force_authenticate

from shop.models import User, Product, Order


class AnonymousTest(APITestCase):


    def setUp(self):
        self.user1 = User.objects.create(role = "US",username = '123')
        self.salesman1 = User.objects.create(role = "SL", username = 'mellstroy')
        self.salesman2 = User.objects.create(role = "SL", username = 'bbb')
        self.product = Product.objects.create(
            salesman = self.salesman1,
            title = "Корм для кота",
            price = "500.00",
            description = "корм для кота",
            count = 5
        )
        self.order = {
            "items": [
                {"product": self.product.id, "quantity": 2}
            ]
        }
        self.user2 = User.objects.create(role = "US", username = 'salivan')

    def test_anonymous_get(self):
        response = self.client.get('/api/orders/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    def test_login_order(self):
        self.client.force_authenticate(user = self.user1)
        response = self.client.post('/api/orders/',{
            "items": [
                {"product": self.product.id, "quantity": 2}
            ]
        },format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.product.refresh_from_db()
        self.assertEqual(self.product.count, 3)

    def test_more_count(self):
        self.client.force_authenticate(user = self.user1)
        response = self.client.post('/api/orders/', {
            "items": [
                {"product": self.product.id, "quantity": 10}
            ]
        }, format='json')
        self.assertEqual(response.status_code,status.HTTP_400_BAD_REQUEST)
        self.product.refresh_from_db()
        self.assertEqual(self.product.count,5)
    def test_user_creates_product(self):
        self.client.force_authenticate(user = self.user1)
        response = self.client.post("/api/products/",
                                    {
                                        "title": "Корм для кота",
                                        "price": "500.00",
                                        "description": "корм для кота",
                                        "count": 5
                                    }
        ,format = 'json')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(Product.objects.count(),1)

    def test_second_seller(self):
        self.client.force_authenticate(user = self.salesman2)
        response = self.client.delete(f'/api/products/{self.product.id}/')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(Product.objects.filter(id=self.product.id).exists(),True)

    def test_second_buyer(self):
        order = Order.objects.create(customer = self.user1)
        self.client.force_authenticate(user = self.user2)
        response = self.client.get("/api/orders/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data),0)
        response2 = self.client.get(f'/api/orders/{order.id}/')
        self.assertEqual(response2.status_code, status.HTTP_404_NOT_FOUND)


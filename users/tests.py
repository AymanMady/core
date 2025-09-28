from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from .models import User

class TestUserDetail(APITestCase):
    def setUp(self) -> None:
        self.user = User.objects.create(name="ali", phone_number="45450502", password="1234")

    def test_get_user(self):
        url = reverse('user_detail', args=(self.user.pk,))
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "ali")
        self.assertEqual(response.data["password"], "1234")

    def test_update_user(self):
        url = reverse('user_detail', args=(self.user.pk,))
        new_data = {
            'name': 'sidi',
            'phone_number': '45450503',
            'password': "1234"
        }
        response = self.client.put(url, new_data, format='json')

        self.assertIn(response.status_code, [status.HTTP_200_OK, status.HTTP_204_NO_CONTENT])
        self.user.refresh_from_db() #refresh the user instance from the database
        self.assertEqual(self.user.name, 'sidi')

    def test_delete_user(self):
        url = reverse('user_detail', args=(self.user.pk,))
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)


class TestUserList(APITestCase):
    def test_get_users(self):
        url = reverse('user_list')
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIsInstance(response.data, list)

    def test_create_user(self):
        url = reverse('user_list')
        data = {
            'name': "moctar",
            'phone_number': "32024454",
            'password': "4444"
        }
        response = self.client.post(url, data=data, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)


from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

User = get_user_model()


class AuthAPITests(APITestCase):
    def _signup_payload(self, **overrides):
        base = {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'password': 'StrongPassword123!',
            'password2': 'StrongPassword123!',
            'first_name': 'Jane',
            'last_name': 'Doe',
            'department': 'Warehouse',
            'role': 'warehouse',
        }
        base.update(overrides)
        return base

    def test_signup_accepts_warehouse_and_returns_tokens(self):
        response = self.client.post('/api/auth/register/', self._signup_payload(), format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)
        self.assertEqual(response.data['user']['role'], 'warehouse')

    def test_signup_rejects_admin_self_registration(self):
        response = self.client.post(
            '/api/auth/register/',
            self._signup_payload(role='admin'),
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('role', response.data)

    def test_signup_rejects_mismatched_passwords(self):
        response = self.client.post(
            '/api/auth/register/',
            self._signup_payload(password2='DifferentPassword123!'),
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_me_requires_authentication(self):
        response = self.client.get('/api/auth/me/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_token_login_includes_user_metadata(self):
        user = User.objects.create_user(
            username='alice',
            email='alice@example.com',
            password='StrongPassword123!',
            role='manager',
        )
        self.assertEqual(str(user), 'alice')

        response = self.client.post(
            '/api/auth/token/',
            {'username': 'alice', 'password': 'StrongPassword123!'},
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['user']['role'], 'manager')

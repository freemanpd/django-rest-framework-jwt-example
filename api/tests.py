from django.contrib.auth import get_user_model
from django.test import TransactionTestCase
from rest_framework.test import APITestCase


class MovieApiTests(APITestCase):
    def test_token_refresh_and_authenticated_movie_request(self):
        username = "viewer"
        password = "local-test-password"
        user = get_user_model().objects.create_user(username=username, password=password)
        self.assertEqual(self.client.get("/api/v1/").status_code, 401)

        issued = self.client.post(
            "/api/token/", {"username": username, "password": password}, format="json"
        )
        self.assertEqual(issued.status_code, 200)
        refreshed = self.client.post(
            "/api/token/refresh/", {"refresh": issued.data["refresh"]}, format="json"
        )
        self.assertEqual(refreshed.status_code, 200)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {refreshed.data['access']}")

        created = self.client.post(
            "/api/v1/",
            {"title": "Example", "released": 2026, "genre": "Drama", "creator": user.pk},
            format="json",
        )
        self.assertEqual(created.status_code, 201)
        listed = self.client.get("/api/v1/")
        self.assertEqual(listed.status_code, 200)
        self.assertEqual([movie["title"] for movie in listed.data["results"]], ["Example"])


class HealthCheckTests(TransactionTestCase):
    def test_database_health_check(self):
        response = self.client.get("/health_check/", {"format": "json"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["DatabaseBackend"], "working")

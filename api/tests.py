from django.test import SimpleTestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient


class HealthCheckAPIViewTests(SimpleTestCase):
	def setUp(self):
		self.client = APIClient()

	def test_health_endpoint_returns_success_or_degraded(self):
		response = self.client.get(reverse('api:health-check'))

		self.assertIn(response.status_code, {status.HTTP_200_OK, status.HTTP_503_SERVICE_UNAVAILABLE})
		self.assertIn('status', response.data)
		self.assertIn('dependencies', response.data)

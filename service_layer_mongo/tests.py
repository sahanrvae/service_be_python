from django.test import SimpleTestCase, override_settings

from service_layer_mongo.services import get_service_health


class ServiceHealthTests(SimpleTestCase):
	@override_settings(MONGO_URI='', REDIS_URL='')
	def test_service_health_returns_expected_shape(self):
		payload = get_service_health()

		self.assertIn(payload['status'], {'ok', 'degraded'})
		self.assertEqual(payload['api_version'], 'v1')
		self.assertIn('mongodb', payload['dependencies'])
		self.assertIn('redis', payload['dependencies'])

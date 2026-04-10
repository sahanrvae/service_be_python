from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from api.permissions import PublicHealthPermission
from api.serializers import HealthStatusSerializer
from service_layer_mongo.services import get_service_health


class HealthCheckAPIView(APIView):
	permission_classes = [PublicHealthPermission]

	def get(self, request):
		payload = get_service_health()
		serializer = HealthStatusSerializer(data=payload)
		serializer.is_valid(raise_exception=True)

		response_status = (
			status.HTTP_200_OK
			if serializer.validated_data["status"] == "ok"
			else status.HTTP_503_SERVICE_UNAVAILABLE
		)
		return Response(serializer.validated_data, status=response_status)

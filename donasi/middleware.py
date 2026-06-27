import json
import logging
from django.utils.deprecation import MiddlewareMixin
from django.utils import timezone

logger = logging.getLogger(__name__)


class RequestLoggingMiddleware(MiddlewareMixin):
    """
    Middleware untuk mencatat (logging) setiap request yang masuk ke REST API.
    Mencatat metode HTTP, path, status code, dan waktu request.
    """

    def process_request(self, request):
        request.start_time = timezone.now()
        logger.info(
            f"[REQUEST] {request.method} {request.path} "
            f"| IP: {self.get_client_ip(request)} "
            f"| Waktu: {request.start_time.strftime('%Y-%m-%d %H:%M:%S')}"
        )

    def process_response(self, request, response):
        if hasattr(request, 'start_time'):
            duration = (timezone.now() - request.start_time).total_seconds() * 1000
            logger.info(
                f"[RESPONSE] {request.method} {request.path} "
                f"| Status: {response.status_code} "
                f"| Durasi: {duration:.2f}ms"
            )
        return response

    def get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            return x_forwarded_for.split(',')[0]
        return request.META.get('REMOTE_ADDR')


class JSONResponseMiddleware(MiddlewareMixin):
    """
    Middleware untuk memastikan semua response error dikembalikan dalam format JSON.
    """

    def process_response(self, request, response):
        if response.status_code == 404:
            response['Content-Type'] = 'application/json'
            response.content = json.dumps({
                'error': 'Endpoint tidak ditemukan',
                'status_code': 404
            })
        elif response.status_code == 405:
            response['Content-Type'] = 'application/json'
            response.content = json.dumps({
                'error': 'Metode HTTP tidak diizinkan',
                'status_code': 405
            })
        return response


import logging
import time

logger = logging.getLogger("api_logger")


class APILoggerMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.perf_counter()

        # ===== REQUEST LOG =====
        user = getattr(request, "user", None)
        authenticated = getattr(user, "is_authenticated", False)

        logger.info(
            "REQUEST | Method: %s | Path: %s | Authenticated: %s",
            request.method,
            request.path,
            authenticated,
        )

        # Processa a requisição
        response = self.get_response(request)

        # ===== RESPONSE LOG =====
        duration = time.perf_counter() - start_time

        logger.info(
            "RESPONSE | Method: %s | Path: %s | Status: %s | Duration: %.2fs",
            request.method,
            request.path,
            response.status_code,
            duration,
        )

        return response

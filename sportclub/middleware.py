import time


class RequestLogMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()

        response = self.get_response(request)

        duration = time.time() - start_time
        print(f"[MIDDLEWARE] Manzil: {request.path} | Vaqt: {duration:.4f} soniya")

        return response
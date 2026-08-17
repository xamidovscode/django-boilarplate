from rest_framework.generics import GenericAPIView
from rest_framework.response import Response

from .mixin import ServiceMixin


class ServiceView(GenericAPIView, ServiceMixin):
    http_method_names = ['get', 'post', 'put', 'patch', 'delete']
    pagination_class = None
    filter_backends = []

    def get_queryset(self):
        pass

    def get_cleaned_data(self):
        return self.request.data

    def get_serializer(self, *args, **kwargs):
        if self.serializer_class:
            kwargs.setdefault('context', self.get_serializer_context())
            return self.serializer_class(*args, **kwargs)
        return None

    def handle_request(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=self.get_cleaned_data())
        if serializer:
            serializer.is_valid(raise_exception=True)
        self.execute_service(serializer=serializer)
        return self.get_response()

    def get_method_handle_request(self, request, *args, **kwargs):
        self.execute_service()
        return self.get_response()

    def post(self, request, *args, **kwargs):
        return self.handle_request(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.handle_request(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.handle_request(request, *args, **kwargs)

    def get(self, request, *args, **kwargs):
        return self.get_method_handle_request(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.get_method_handle_request(request, *args, **kwargs)

    def get_response(self):
        return Response(self.service.response)

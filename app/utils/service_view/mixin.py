from .base import BaseService

class ServiceMixin:
    service_class = None

    def get_service_params(self):
        return {
            'request': self.request,
            'view': self,
            'user': self.request.user,
        }

    def execute_service(self, serializer=None, *args, **kwargs):
        self.service: BaseService = self.service_class(**self.get_service_params())
        return self.service.execute(serializer, *args, **kwargs)

import logging
from abc import ABC, abstractmethod
from typing import Any

from rest_framework.exceptions import ValidationError
from rest_framework.request import Request


class BaseService(ABC):
    logger = logging.getLogger('BaseService')
    return_result_directly = False

    def __init__(self, request, view, user, *args, **kwargs):
        self.request: Request = request
        self.view = view
        self.user = user
        self.args = args
        self.kwargs = kwargs

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        cls.logger = logging.getLogger(f"{cls.__module__}.{cls.__name__}")

    def execute(self, serializer=None, *args, **kwargs):
        self._result = self.handle(serializer, *args, **kwargs)
        return self.result

    @property
    def result(self):
        assert hasattr(self, '_result'), 'Result is not set yet.'
        return self._result

    @property
    def response(self):
        if self.return_result_directly:
            return self.result
        return {'success': True}

    def paginate(self, queryset, serializer_class):
        page = self.view.paginate_queryset(queryset)
        if page is None:
            return serializer_class(queryset, many=True).data
        data = serializer_class(page, many=True).data
        return self.view.get_paginated_response(data).data

    @staticmethod
    def error(text):
        return ValidationError(text)

    @abstractmethod
    def handle(self, serializer=None, *args, **kwargs) -> Any:
        raise NotImplementedError

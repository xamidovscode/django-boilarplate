from typing import Any

from utils.service_view import BaseService

from apps.leads.endpoints.pipelines.services import PipelineListService


class TestService(BaseService):
    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        pipelines = PipelineListService(
            request=self.request,
            view=self.view,
            user=self.user,
        ).execute()
        return {
            "success": True,
            "pipelines": pipelines,
        }

from typing import Any

from utils.service_view import BaseService

# ServiceView'ni ishlatishni ko'rsatish uchun oddiy xotiradagi "ombor".
# Real endpoint'da bu yerda model queryset'i bo'ladi.
EXAMPLE_STORE: dict[int, dict] = {
    1: {"id": 1, "name": "Birinchi", "description": "Example obyekt"},
}


class ExampleListService(BaseService):
    """GET — natijani to'g'ridan-to'g'ri qaytaradi."""

    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        return list(EXAMPLE_STORE.values())


class ExampleCreateService(BaseService):
    """POST — serializer tekshirilgan ma'lumot bilan ishlaydi."""

    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        data = serializer.validated_data
        if any(item["name"] == data["name"] for item in EXAMPLE_STORE.values()):
            raise self.error("Bunday nomli obyekt allaqachon mavjud.")

        pk = max(EXAMPLE_STORE, default=0) + 1
        obj = {"id": pk, "name": data["name"], "description": data["description"]}
        EXAMPLE_STORE[pk] = obj
        self.logger.info("Example yaratildi: id=%s, user=%s", pk, self.user)
        return obj


class ExampleUpdateService(BaseService):
    """PATCH — pk view'dan `get_service_params()` orqali keladi."""

    return_result_directly = True

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        obj = self.get_object()
        obj.update(serializer.validated_data)
        self.logger.info("Example yangilandi: id=%s", obj["id"])
        return obj

    def get_object(self) -> dict:
        pk = self.kwargs["pk"]
        obj = EXAMPLE_STORE.get(pk)
        if obj is None:
            raise self.error(f"id={pk} bo'yicha obyekt topilmadi.")
        return obj


class ExampleDeleteService(BaseService):
    """DELETE — serializer yo'q, javob {"success": true}."""

    def handle(self, serializer=None, *args, **kwargs) -> Any:
        pk = self.kwargs["pk"]
        if pk not in EXAMPLE_STORE:
            raise self.error(f"id={pk} bo'yicha obyekt topilmadi.")

        del EXAMPLE_STORE[pk]
        self.logger.info("Example o'chirildi: id=%s", pk)

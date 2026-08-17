from rest_framework.exceptions import ValidationError

TRUE_VALUES = {"true", "1", "yes"}
FALSE_VALUES = {"false", "0", "no"}


def parse_bool_param(params, key):
    """Query-param'dagi bool qiymat. Param berilmagan bo'lsa None qaytadi."""
    raw = params.get(key)
    if raw is None or raw == "":
        return None

    value = str(raw).strip().lower()
    if value in TRUE_VALUES:
        return True
    if value in FALSE_VALUES:
        return False

    raise ValidationError({key: f"`true` yoki `false` bo'lishi kerak, `{raw}` emas."})


def filter_by_is_deleted(queryset, params):
    """O'chirilgan yozuvlarni front boshqaradi: param bo'lmasa hammasi qaytadi."""
    value = parse_bool_param(params, "is_deleted")
    if value is None:
        return queryset
    return queryset.filter(is_deleted=value)

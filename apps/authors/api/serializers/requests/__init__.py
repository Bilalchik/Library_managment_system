from apps.authors.api.serializers.requests.create import AuthorCreateRequestSerializer
from apps.authors.api.serializers.requests.destroy import AuthorDestroyRequestSerializer
from apps.authors.api.serializers.requests.list_query import AuthorListQuerySerializer
from apps.authors.api.serializers.requests.partial_update import AuthorPartialUpdateRequestSerializer
from apps.authors.api.serializers.requests.update import AuthorUpdateRequestSerializer

__all__ = [
    "AuthorListQuerySerializer",
    "AuthorCreateRequestSerializer",
    "AuthorUpdateRequestSerializer",
    "AuthorPartialUpdateRequestSerializer",
    "AuthorDestroyRequestSerializer",
]

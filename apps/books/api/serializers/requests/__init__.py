from apps.books.api.serializers.requests.create import BookCreateRequestSerializer
from apps.books.api.serializers.requests.destroy import BookDestroyRequestSerializer
from apps.books.api.serializers.requests.list_query import BookListQuerySerializer
from apps.books.api.serializers.requests.partial_update import BookPartialUpdateRequestSerializer
from apps.books.api.serializers.requests.update import BookUpdateRequestSerializer

__all__ = [
    "BookListQuerySerializer",
    "BookCreateRequestSerializer",
    "BookUpdateRequestSerializer",
    "BookPartialUpdateRequestSerializer",
    "BookDestroyRequestSerializer",
]

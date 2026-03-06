from apps.authors.api.views.author_viewset import AuthorViewSet
from apps.books.api.views.book_viewset import BookViewSet


def test_book_viewset_has_action_specific_serializers():
    assert set(BookViewSet.request_serializer_map.keys()) == {
        "list",
        "create",
        "update",
        "partial_update",
        "destroy",
    }
    assert set(BookViewSet.response_serializer_map.keys()) == {
        "list",
        "retrieve",
        "create",
        "update",
        "partial_update",
    }


def test_author_viewset_has_action_specific_serializers():
    assert set(AuthorViewSet.request_serializer_map.keys()) == {
        "list",
        "create",
        "update",
        "partial_update",
        "destroy",
    }
    assert set(AuthorViewSet.response_serializer_map.keys()) == {
        "list",
        "retrieve",
        "create",
        "update",
        "partial_update",
    }

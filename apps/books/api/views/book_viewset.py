from rest_framework import status, viewsets
from rest_framework.response import Response

from apps.books.api.serializers.requests import (
    BookCreateRequestSerializer,
    BookDestroyRequestSerializer,
    BookListQuerySerializer,
    BookPartialUpdateRequestSerializer,
    BookUpdateRequestSerializer,
)
from apps.books.api.serializers.responses import (
    BookCreateResponseSerializer,
    BookListResponseSerializer,
    BookRetrieveResponseSerializer,
    BookUpdateResponseSerializer,
)
from apps.books.filters.book_filter import BookFilter
from apps.books.selectors.book_selector import BookSelector
from apps.books.services.book_service import BookService


class BookViewSet(viewsets.ModelViewSet):
    filterset_class = BookFilter
    search_fields = ("title", "authors__last_name")
    ordering_fields = ("publication_date", "genre", "author_last_name")
    ordering = ("-publication_date",)

    request_serializer_map = {
        "list": BookListQuerySerializer,
        "create": BookCreateRequestSerializer,
        "update": BookUpdateRequestSerializer,
        "partial_update": BookPartialUpdateRequestSerializer,
        "destroy": BookDestroyRequestSerializer,
    }
    response_serializer_map = {
        "list": BookListResponseSerializer,
        "retrieve": BookRetrieveResponseSerializer,
        "create": BookCreateResponseSerializer,
        "update": BookUpdateResponseSerializer,
        "partial_update": BookUpdateResponseSerializer,
    }

    def get_queryset(self):
        return BookSelector.base_queryset()

    def _get_request_serializer(self, *, data=None):
        serializer_cls = self.request_serializer_map[self.action]
        return serializer_cls(data=data)

    def _get_response_serializer(self, *args, many=False):
        serializer_cls = self.response_serializer_map[self.action]
        return serializer_cls(*args, many=many)

    def list(self, request, *args, **kwargs):
        query_serializer = self._get_request_serializer(data=request.query_params)
        query_serializer.is_valid(raise_exception=True)

        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self._get_response_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = self._get_response_serializer(queryset, many=True)
        return Response(serializer.data)

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self._get_response_serializer(instance)
        return Response(serializer.data)

    def create(self, request, *args, **kwargs):
        request_serializer = self._get_request_serializer(data=request.data)
        request_serializer.is_valid(raise_exception=True)
        book = BookService.create_book(request_serializer.validated_data)

        response_serializer = self._get_response_serializer(book)
        return Response(response_serializer.data, status=status.HTTP_201_CREATED)

    def update(self, request, *args, **kwargs):
        instance = self.get_object()
        request_serializer = self._get_request_serializer(data=request.data)
        request_serializer.is_valid(raise_exception=True)
        book = BookService.update_book(instance, request_serializer.validated_data, partial=False)

        response_serializer = self._get_response_serializer(book)
        return Response(response_serializer.data)

    def partial_update(self, request, *args, **kwargs):
        instance = self.get_object()
        request_serializer = self._get_request_serializer(data=request.data)
        request_serializer.is_valid(raise_exception=True)
        book = BookService.update_book(instance, request_serializer.validated_data, partial=True)

        response_serializer = self._get_response_serializer(book)
        return Response(response_serializer.data)

    def destroy(self, request, *args, **kwargs):
        request_serializer = self._get_request_serializer(data=request.data)
        request_serializer.is_valid(raise_exception=True)

        instance = self.get_object()
        instance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

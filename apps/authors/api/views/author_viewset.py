from rest_framework import status, viewsets
from rest_framework.response import Response

from apps.authors.api.serializers.requests import (
    AuthorCreateRequestSerializer,
    AuthorDestroyRequestSerializer,
    AuthorListQuerySerializer,
    AuthorPartialUpdateRequestSerializer,
    AuthorUpdateRequestSerializer,
)
from apps.authors.api.serializers.responses import (
    AuthorCreateResponseSerializer,
    AuthorListResponseSerializer,
    AuthorRetrieveResponseSerializer,
    AuthorUpdateResponseSerializer,
)
from apps.authors.selectors.author_selector import AuthorSelector
from apps.authors.services.author_service import AuthorService


class AuthorViewSet(viewsets.ModelViewSet):
    search_fields = ("first_name", "last_name")
    ordering_fields = ("first_name", "last_name")
    ordering = ("last_name", "first_name")

    request_serializer_map = {
        "list": AuthorListQuerySerializer,
        "create": AuthorCreateRequestSerializer,
        "update": AuthorUpdateRequestSerializer,
        "partial_update": AuthorPartialUpdateRequestSerializer,
        "destroy": AuthorDestroyRequestSerializer,
    }
    response_serializer_map = {
        "list": AuthorListResponseSerializer,
        "retrieve": AuthorRetrieveResponseSerializer,
        "create": AuthorCreateResponseSerializer,
        "update": AuthorUpdateResponseSerializer,
        "partial_update": AuthorUpdateResponseSerializer,
    }

    def get_queryset(self):
        return AuthorSelector.base_queryset()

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
        author = AuthorService.create_author(request_serializer.validated_data)

        response_serializer = self._get_response_serializer(author)
        return Response(response_serializer.data, status=status.HTTP_201_CREATED)

    def update(self, request, *args, **kwargs):
        instance = self.get_object()
        request_serializer = self._get_request_serializer(data=request.data)
        request_serializer.is_valid(raise_exception=True)
        author = AuthorService.update_author(instance, request_serializer.validated_data)

        response_serializer = self._get_response_serializer(author)
        return Response(response_serializer.data)

    def partial_update(self, request, *args, **kwargs):
        instance = self.get_object()
        request_serializer = self._get_request_serializer(data=request.data)
        request_serializer.is_valid(raise_exception=True)
        author = AuthorService.update_author(instance, request_serializer.validated_data)

        response_serializer = self._get_response_serializer(author)
        return Response(response_serializer.data)

    def destroy(self, request, *args, **kwargs):
        request_serializer = self._get_request_serializer(data=request.data)
        request_serializer.is_valid(raise_exception=True)

        instance = self.get_object()
        instance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

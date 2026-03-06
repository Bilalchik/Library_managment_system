import datetime

import pytest

from apps.references.constants.codes import GenreCodes
from apps.references.models import Genre
from tests.factories import AuthorFactory, BookFactory


@pytest.mark.django_db
def test_create_book_with_legacy_genre_code(auth_client):
    author = AuthorFactory()
    payload = {
        "title": "API Design",
        "summary": "Short summary",
        "isbn": "9781111111111",
        "authors": [author.id],
        "publication_date": datetime.date(2024, 1, 1),
        "genre": GenreCodes.SCIENCE,
    }

    response = auth_client.post("/api/v1/books/", payload, format="json")

    assert response.status_code == 201
    assert response.data["title"] == payload["title"]
    assert response.data["genre"] == GenreCodes.SCIENCE
    assert response.data["genre_meta"]["code"] == GenreCodes.SCIENCE


@pytest.mark.django_db
def test_create_book_with_genre_id(auth_client):
    author = AuthorFactory()
    genre = Genre.objects.get(code=GenreCodes.FANTASY)

    payload = {
        "title": "Fantasy API",
        "summary": "Short summary",
        "isbn": "9781111111112",
        "authors": [author.id],
        "publication_date": datetime.date(2024, 1, 1),
        "genre_id": genre.id,
    }

    response = auth_client.post("/api/v1/books/", payload, format="json")

    assert response.status_code == 201
    assert response.data["genre"] == genre.code
    assert response.data["genre_meta"]["id"] == genre.id


@pytest.mark.django_db
def test_inactive_genre_rejected(auth_client):
    author = AuthorFactory()
    genre = Genre.objects.get(code=GenreCodes.HISTORY)
    genre.is_active = False
    genre.save(update_fields=["is_active"])

    payload = {
        "title": "History API",
        "summary": "Short summary",
        "isbn": "9781111111113",
        "authors": [author.id],
        "publication_date": datetime.date(2024, 1, 1),
        "genre": genre.code,
    }

    response = auth_client.post("/api/v1/books/", payload, format="json")

    assert response.status_code == 400
    assert "genre" in response.data


@pytest.mark.django_db
def test_books_search_filter_and_ordering(auth_client):
    author_1 = AuthorFactory(last_name="Anderson")
    author_2 = AuthorFactory(last_name="Brown")

    BookFactory(title="Python Basics", publication_date=datetime.date(2023, 1, 1), authors=[author_1])
    BookFactory(title="Django Guide", publication_date=datetime.date(2024, 1, 1), authors=[author_2])

    search_response = auth_client.get("/api/v1/books/?search=Python")
    assert search_response.status_code == 200
    assert search_response.data["count"] == 1

    filter_response = auth_client.get(f"/api/v1/books/?genre={GenreCodes.FICTION}")
    assert filter_response.status_code == 200
    assert filter_response.data["count"] == 2

    order_response = auth_client.get("/api/v1/books/?ordering=publication_date")
    assert order_response.status_code == 200
    titles = [item["title"] for item in order_response.data["results"]]
    assert titles == ["Python Basics", "Django Guide"]

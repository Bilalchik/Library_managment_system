import datetime

import pytest
from django.core.exceptions import ValidationError
from django.db import IntegrityError

from apps.authors.models import Author
from apps.favorites.models import Favorite
from apps.references.models import Genre
from tests.factories import AuthorFactory, BookFactory, UserFactory


@pytest.mark.django_db
def test_author_date_of_death_validation():
    author = Author(
        first_name="Ivan",
        last_name="Petrov",
        date_of_birth=datetime.date(2000, 1, 1),
        date_of_death=datetime.date(1999, 1, 1),
    )

    with pytest.raises(ValidationError):
        author.save()


@pytest.mark.django_db
def test_book_isbn_must_be_unique():
    book = BookFactory(isbn="9781234567890")

    with pytest.raises(IntegrityError):
        BookFactory(isbn=book.isbn)


@pytest.mark.django_db
def test_favorite_unique_user_book_constraint():
    user = UserFactory()
    author = AuthorFactory()
    book = BookFactory(authors=[author])

    Favorite.objects.create(user=user, book=book)

    with pytest.raises(IntegrityError):
        Favorite.objects.create(user=user, book=book)


@pytest.mark.django_db
def test_reference_genre_exists_from_seed():
    assert Genre.objects.filter(code="fiction").exists()

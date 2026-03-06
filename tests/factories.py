import datetime

import factory
from django.contrib.auth import get_user_model
from factory.django import DjangoModelFactory

from apps.authors.models import Author
from apps.books.models import Book
from apps.references.constants.codes import GenreCodes, NotificationKindCodes
from apps.references.models import Genre, NotificationKind

User = get_user_model()


def get_default_genre():
    genre, _ = Genre.objects.get_or_create(
        code=GenreCodes.FICTION,
        defaults={"name": "Fiction", "is_active": True, "sort_order": 10},
    )
    return genre


def get_notification_kind(code: str):
    defaults = {
        NotificationKindCodes.NEW_BOOKS: {"name": "New books digest", "sort_order": 10},
        NotificationKindCodes.ANNIVERSARY: {"name": "Anniversary books", "sort_order": 20},
    }
    kind, _ = NotificationKind.objects.get_or_create(
        code=code,
        defaults={**defaults.get(code, {"name": code, "sort_order": 99}), "is_active": True},
    )
    return kind


class UserFactory(DjangoModelFactory):
    class Meta:
        model = User
        skip_postgeneration_save = True

    email = factory.Sequence(lambda n: f"user{n}@example.com")
    first_name = factory.Faker("first_name")
    last_name = factory.Faker("last_name")
    is_active = True

    @factory.post_generation
    def password(self, create, extracted, **kwargs):
        raw_password = extracted or "StrongPass123!"
        self.set_password(raw_password)
        if create:
            self.save(update_fields=["password"])


class AuthorFactory(DjangoModelFactory):
    class Meta:
        model = Author

    first_name = factory.Faker("first_name")
    last_name = factory.Faker("last_name")
    biography = factory.Faker("text", max_nb_chars=120)
    date_of_birth = datetime.date(1970, 1, 1)


class BookFactory(DjangoModelFactory):
    class Meta:
        model = Book
        skip_postgeneration_save = True

    title = factory.Sequence(lambda n: f"Book {n}")
    summary = factory.Faker("sentence")
    isbn = factory.Sequence(lambda n: f"978000000{n:04d}")
    publication_date = datetime.date(2020, 1, 1)
    genre_ref = factory.LazyFunction(get_default_genre)

    @factory.post_generation
    def authors(self, create, extracted, **kwargs):
        if not create:
            return
        if extracted:
            for author in extracted:
                self.authors.add(author)
        else:
            self.authors.add(AuthorFactory())

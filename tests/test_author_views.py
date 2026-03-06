import datetime

import pytest

from tests.factories import AuthorFactory


@pytest.mark.django_db
def test_authors_list_requires_auth(api_client):
    response = api_client.get("/api/v1/authors/")
    assert response.status_code == 401


@pytest.mark.django_db
def test_author_crud_flow(auth_client):
    create_payload = {
        "first_name": "Leo",
        "last_name": "Tolstoy",
        "biography": "Classic writer",
        "date_of_birth": datetime.date(1828, 9, 9),
        "date_of_death": datetime.date(1910, 11, 20),
    }

    create_response = auth_client.post("/api/v1/authors/", create_payload, format="json")
    assert create_response.status_code == 201
    author_id = create_response.data["id"]

    list_response = auth_client.get("/api/v1/authors/")
    assert list_response.status_code == 200
    assert list_response.data["count"] == 1

    patch_response = auth_client.patch(
        f"/api/v1/authors/{author_id}/",
        {"biography": "Updated biography"},
        format="json",
    )
    assert patch_response.status_code == 200
    assert patch_response.data["biography"] == "Updated biography"

    delete_response = auth_client.delete(f"/api/v1/authors/{author_id}/")
    assert delete_response.status_code == 204


@pytest.mark.django_db
def test_authors_detail(auth_client):
    author = AuthorFactory()

    response = auth_client.get(f"/api/v1/authors/{author.id}/")

    assert response.status_code == 200
    assert response.data["id"] == author.id

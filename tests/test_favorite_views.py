import pytest

from tests.factories import BookFactory


@pytest.mark.django_db
def test_add_list_remove_and_clear_favorites(auth_client):
    book_1 = BookFactory()
    book_2 = BookFactory()

    add_1 = auth_client.post(f"/api/v1/favorites/{book_1.id}/")
    add_2 = auth_client.post(f"/api/v1/favorites/{book_2.id}/")

    assert add_1.status_code == 201
    assert add_2.status_code == 201

    list_response = auth_client.get("/api/v1/favorites/")
    assert list_response.status_code == 200
    assert list_response.data["count"] == 2

    remove_response = auth_client.delete(f"/api/v1/favorites/{book_1.id}/")
    assert remove_response.status_code == 204

    clear_response = auth_client.delete("/api/v1/favorites/clear/")
    assert clear_response.status_code == 200

    final_list = auth_client.get("/api/v1/favorites/")
    assert final_list.data["count"] == 0

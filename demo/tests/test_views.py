import pytest
from django.urls import reverse

@pytest.mark.django_db
def test_item_list_page(client):
    response = client.get(reverse("item_list"))
    assert response.status_code == 200
    assert b"Available Items" in response.content

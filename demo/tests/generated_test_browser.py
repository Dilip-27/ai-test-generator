
import pytest
from django.test import Client

@pytest.mark.django_db
def test_ai_generated_case():
    client = Client()
    # Description: Landing page has wrong heading, empty item list, and missing submit button

    response = client.get('/')
    assert response.status_code == 200
    # Check for missing elements or wrong heading
    content = response.content.decode('utf-8')
    assert "Landing Page" in content  # AI expected heading
    assert "Submit" in content  # AI expected button

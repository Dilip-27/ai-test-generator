"""AI-generated test from http://127.0.0.1:8000/blog/"""

import pytest
from django.test import Client

@pytest.mark.django_db
def test_auto_generated():
    client = Client()
    response = client.get("http://127.0.0.1:8000/blog/")
    assert response.status_code == 200, "❌ Page did not load successfully"
    content = response.content.decode("utf-8")
    assert "Landing Page" in content, "❌ Heading issue detected"

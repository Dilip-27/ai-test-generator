```python
import pytest
from django.test import TestCase, Client
from django.urls import reverse

@pytest.mark.django_db
def test_item_list_pageDisplaysItemList():
    # Create a test client
    client = Client()

    # Create some test items
    from yourapp.models import Item
    Item.objects.create(name="Item 1")
    Item.objects.create(name="Item 2")
    Item.objects.create(name="Item 3")

    # Get the item list page
    response = client.get(reverse('item_list'))

    # Check if the page returns a 200 status code
    assert response.status_code == 200

    # Check if the page displays the item list
    assert "Item 1" in response.content.decode()
    assert "Item 2" in response.content.decode()
    assert "Item 3" in response.content.decode()
```
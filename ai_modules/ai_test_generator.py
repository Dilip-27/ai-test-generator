# ai_modules/ai_test_generator.py
import re
import requests
from bs4 import BeautifulSoup

def generate_test_case_from_url(url: str) -> str:
    """
    Generate a simple Django test based on UI and logic issues.
    """
    response = requests.get(url)
    html = response.text
    soup = BeautifulSoup(html, "html.parser")

    issues = []

    # Check heading
    h1 = soup.find("h1")
    if not h1:
        issues.append("Heading missing")
    elif h1.text.strip() != "Landing Page":
        issues.append("Heading incorrect")

    # Check submit button
    submit_btn = soup.find("button", text=re.compile("submit", re.I)) \
                 or soup.find("input", {"type": "submit"})
    if not submit_btn:
        issues.append("Submit button missing")

    # Check items
    if soup.find("li", text=re.compile("No items", re.I)):
        issues.append("Items list empty")

    # Generate pytest code
    test_code = f'''"""AI-generated test from {url}"""

import pytest
from django.test import Client

@pytest.mark.django_db
def test_auto_generated():
    client = Client()
    response = client.get("{url}")
    assert response.status_code == 200, "❌ Page did not load successfully"
    content = response.content.decode("utf-8")
'''

    for issue in issues:
        if "heading" in issue.lower():
            test_code += '    assert "Landing Page" in content, "❌ Heading issue detected"\n'
        elif "submit" in issue.lower():
            test_code += '    assert "Submit" in content, "❌ Submit button missing"\n'
        elif "items" in issue.lower():
            test_code += '    assert "No items" not in content, "❌ Items list is empty"\n'

    if not issues:
        test_code += '    assert True, "✅ No issues detected"\n'

    return test_code


def save_ai_test(code):
    test_path = "demo/tests/generated_test_auto.py"
    import os
    os.makedirs(os.path.dirname(test_path), exist_ok=True)
    with open(test_path, "w", encoding="utf-8") as f:
        f.write(code)
    return test_path

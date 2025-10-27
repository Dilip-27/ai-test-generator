from django.shortcuts import render
from ai_modules.ai_test_generator import generate_test_case_from_url

from ai_modules.ai_defect_predictor import predict_defect
import os

# ----------------------------
# Landing page (deliberate issues)
# ----------------------------
def landing_page(request):
    """
    A landing page intentionally containing issues:
      - Heading says "Welcome" (should be 'Landing Page' or 'Available Items')
      - Items list is empty
      - Submit button is missing
    """
    issues = [
        "Heading is 'Welcome' instead of 'Landing Page'",
        "Items list is empty",
        "Submit button is missing"
    ]
    items = []  # empty on purpose
    return render(request, "demo/landing.html", {"items": items, "issues": issues})


# ----------------------------
# Item list page (used by tests)
# ----------------------------
def item_list(request):
    """
    Page used by automated tests: shows available items heading.
    Initially contains no items (so tests can exercise empty-state behavior).
    """
    # You can populate items with test/demo data if you want to test non-empty list:
    items = []  # [] or e.g. [{"name": "Item 1", "description": "desc"}]
    return render(request, "demo/item_list.html", {"items": items})



def blog_view(request):
    posts = [
        {"title": "First post", "content": "Hello world", "author": "Alice"}
    ]
    context = {"post": posts[0]}
    return render(request, 'demo/blog.html', context)



from django.shortcuts import render
from ai_modules.ai_test_generator import generate_test_case_from_url
import os
import io
import sys
import pytest
import requests
from bs4 import BeautifulSoup

def generate_ai_test(request):
    context = {}
    if request.method == "POST":
        url = request.POST.get("url", "http://127.0.0.1:8000/")
        code = generate_test_case_from_url(url)

        # Save generated test
        file_path = os.path.join("demo", "tests", "generated_test_auto.py")
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(code)

        # 🧩 Collect checks list
        checks = []

        # 🧪 Try fetching the page directly to detect template/HTML issues
        try:
            response = requests.get(url)
            html = response.text
            soup = BeautifulSoup(html, "html.parser")

            # Check if the page loaded
            if response.status_code == 200:
                checks.append({"desc": "Page loaded successfully", "status": "Pass"})
            else:
                checks.append({"desc": f"Page returned {response.status_code}", "status": "Fail"})

            # Check for heading
            h1 = soup.find("h1")
            if not h1:
                checks.append({"desc": "Missing <h1> heading", "status": "Fail"})
            else:
                checks.append({"desc": f"Heading found: {h1.text.strip()}", "status": "Pass"})

            # Check for content & author
            if "Content:" in html:
                checks.append({"desc": "Post content visible", "status": "Pass"})
            else:
                checks.append({"desc": "Post content missing", "status": "Fail"})

            if "Author:" in html:
                checks.append({"desc": "Author shown correctly", "status": "Pass"})
            else:
                checks.append({"desc": "Author missing (possible template error)", "status": "Fail"})

            # Detect common Django template issues
            if "{%" in html and "%}" not in html:
                checks.append({"desc": "Unclosed Django tag detected", "status": "Fail"})
            if "{% if" in html and "endif" not in html:
                checks.append({"desc": "Possible missing {% endif %}", "status": "Fail"})
            if html.count("<div>") != html.count("</div>"):
                checks.append({"desc": "Unclosed <div> tag found", "status": "Fail"})

        except Exception as e:
            checks.append({"desc": f"Page could not be loaded: {e}", "status": "Fail"})

        # 🧾 Run pytest to validate generated test
        buf = io.StringIO()
        old_stdout, old_stderr = sys.stdout, sys.stderr
        sys.stdout, sys.stderr = buf, buf
        try:
            pytest_args = [file_path, "-v", "--tb=short", "--disable-warnings"]
            pytest.main(pytest_args)
        finally:
            sys.stdout, sys.stderr = old_stdout, old_stderr

        test_output = buf.getvalue()
        buf.close()

        # Parse pytest output
        for line in test_output.splitlines():
            if "FAILED" in line:
                checks.append({"desc": line.strip(), "status": "Fail"})
            elif "PASSED" in line:
                checks.append({"desc": line.strip(), "status": "Pass"})

        context = {
            "file_path": file_path,
            "checks": checks,
            "url": url
        }

    return render(request, "demo/ai_test.html", context)

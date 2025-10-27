from ai_modules.ai_test_generator import generate_test_case

def test_ai_creates_test(tmp_path):
    text = "The homepage should load successfully and return status 200."
    code = generate_test_case(text)

    f = tmp_path / "ai_generated_test.py"
    # ✅ Write using UTF-8 to handle emoji output
    f.write_text(code, encoding="utf-8")

    assert "def test_" in code, "❌ AI did not generate a valid test function"

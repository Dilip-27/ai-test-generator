from django.core.management.base import BaseCommand
import subprocess
from ai_modules.ai_test_generator import generate_test_case_from_url, save_ai_test
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')


class Command(BaseCommand):
    help = "Run AI analysis on your web app and generate + execute readable tests"

    def handle(self, *args, **options):
        url = "http://127.0.0.1:8000/"
        self.stdout.write(self.style.MIGRATE_HEADING("🤖 AI Test Runner"))
        self.stdout.write(self.style.HTTP_INFO(f"🔍 Analyzing page: {url}\n"))

        # Generate test file
        code = generate_test_case_from_url(url)
        test_file = save_ai_test(code)

        self.stdout.write(self.style.SUCCESS(f"✅ Test file created: {test_file}\n"))
        self.stdout.write(self.style.MIGRATE_HEADING("🧪 Executing AI Tests...\n"))

        # Run pytest and capture output
        result = subprocess.run(["pytest", test_file, "-v", "--tb=short", "--disable-warnings"], capture_output=True, text=True)

        output = result.stdout

        # Display readable results
        if "FAILED" in output:
            self.stdout.write(self.style.ERROR("❌ Some AI tests failed!"))
            # Extract errors for cleaner output
            issues = re.findall(r"AssertionError: (.+)", output)
            for i, issue in enumerate(issues, 1):
                self.stdout.write(f"  {i}. {issue}")
        else:
            self.stdout.write(self.style.SUCCESS("✅ All AI-generated tests passed!"))

        # Save pytest logs for debugging
        with open("ai_test_log.txt", "w", encoding="utf-8") as f:
            f.write(output)

        self.stdout.write(self.style.HTTP_INFO("\n📝 Full test log saved to: ai_test_log.txt"))

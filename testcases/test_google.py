import pytest


@pytest.mark.usefixtures("docker_browser")
class TestGoogle:
    def test_google_home(self):
        self.driver.get("https://www.google.com")
        assert "Google" in self.driver.title
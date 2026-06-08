import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

class TestEdgeCases:

    @pytest.mark.parametrize("post_id, expected_status", [
        (1, 200),
        (100, 200),
        (9999, 404),
        (-1, 404),
        ("abc", 404),
    ])
    def test_get_post_status(self, post_id, expected_status):
        response = requests.get(f"{BASE_URL}/posts/{post_id}")
        assert response.status_code == expected_status

    def test_create_post_missing_title(self):
        new_post = {
            "body": "No title here",
            "userId": 1
        }
        response = requests.post(f"{BASE_URL}/posts", json=new_post)
        # JSONPlaceholder is lenient so still returns 201
        # but in a real API this should return 400
        assert response.status_code == 201

    def test_create_post_empty_body(self):
        response = requests.post(f"{BASE_URL}/posts", json={})
        assert response.status_code == 201
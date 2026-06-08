import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

@pytest.fixture
def post():
    response = requests.get(f"{BASE_URL}/posts/1")
    return response.json()

class TestPosts:
    def test_get_all(self):
        response = requests.get(f"{BASE_URL}/posts")
        assert response.status_code == 200

    def test_get_single(self):
        response = requests.get(f"{BASE_URL}/posts/5")
        assert response.status_code == 200
        assert response.json()["id"] == 5

    def test_create(self):
        new_post = {
            "title": "My test post",
            "body": "This is automated!",
            "userId": 1
        }
        response = requests.post(f"{BASE_URL}/posts", json=new_post)
        data = response.json()
        assert response.status_code == 201
        assert data["title"] == "My test post"

    def test_delete(self):
        response = requests.delete(f"{BASE_URL}/posts/1")
        assert response.status_code == 200

    def test_has_title(self, post):
        assert "title" in post

    def test_has_userId(self, post):
        assert "userId" in post

class TestComments:
    def test_get_comments(self):
        response = requests.get(f"{BASE_URL}/posts/1/comments")
        assert response.status_code == 200

    def test_comments_have_email(self):
        response = requests.get(f"{BASE_URL}/posts/1/comments")
        comments = response.json()
        for comment in comments:
            assert "email" in comment
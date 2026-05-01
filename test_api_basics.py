"""Same suite as api_basics.py, run with pytest.

Run: pytest api_basics_pytest.py -v
"""

import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


@pytest.fixture
def base_url():
    return BASE_URL


def test_get_single_post(base_url):
    r = requests.get(f"{base_url}/posts/1")
    assert r.status_code == 200
    data = r.json()
    assert set(data.keys()) == {"userId", "id", "title", "body"}
    assert data["id"] == 1


def test_get_nonexistent_post_returns_404(base_url):
    r = requests.get(f"{base_url}/posts/99999")
    assert r.status_code == 404


def test_create_post(base_url):
    payload = {"title": "API testing practice", "body": "Hello world", "userId": 1}
    r = requests.post(f"{base_url}/posts", json=payload)
    assert r.status_code == 201
    data = r.json()
    assert data["title"] == payload["title"]
    assert "id" in data


def test_filter_posts_by_user(base_url):
    r = requests.get(f"{base_url}/posts", params={"userId": 1})
    assert r.status_code == 200
    posts = r.json()
    assert len(posts) > 0
    assert all(p["userId"] == 1 for p in posts)


@pytest.mark.parametrize("user_id,expected_email", [
    (1, "Sincere@april.biz"),
    (2, "Shanna@melissa.tv"),
    (3, "Nathan@yesenia.net"),
])
def test_user_email(base_url, user_id, expected_email):
    r = requests.get(f"{base_url}/users/{user_id}")
    assert r.status_code == 200
    assert r.json()["email"] == expected_email

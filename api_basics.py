"""API testing practice against JSONPlaceholder.

JSONPlaceholder is a free fake REST API at https://jsonplaceholder.typicode.com.
No auth required, no setup needed beyond `pip install requests`. Writes are
simulated (responses look real but nothing persists), which is perfect for
practicing POST without breaking anything.

Run: python api_basics.py
"""

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_single_post():
    """GET an existing post, verify status and shape."""
    r = requests.get(f"{BASE_URL}/posts/1")
    assert r.status_code == 200, f"Expected 200, got {r.status_code}"

    data = r.json()
    assert set(data.keys()) == {"userId", "id", "title", "body"}, f"Unexpected keys: {data.keys()}"
    assert data["id"] == 1
    assert isinstance(data["title"], str) and len(data["title"]) > 0
    print("test_get_single_post PASSED")


def test_get_nonexistent_post_returns_404():
    """Negative test, requesting a missing resource should return 404."""
    r = requests.get(f"{BASE_URL}/posts/99999")
    assert r.status_code == 404, f"Expected 404, got {r.status_code}"
    print("test_get_nonexistent_post_returns_404 PASSED")


def test_create_post():
    """POST a new post, verify the API echoes our body back with an id."""
    payload = {"title": "API testing practice", "body": "Hello world", "userId": 1}
    r = requests.post(f"{BASE_URL}/posts", json=payload)

    assert r.status_code == 201, f"Expected 201, got {r.status_code}"
    data = r.json()
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]
    assert "id" in data, "Server should assign an id"
    print("test_create_post PASSED")


def test_filter_posts_by_user():
    """GET with query parameters, verify response is a filtered list."""
    r = requests.get(f"{BASE_URL}/posts", params={"userId": 1})

    assert r.status_code == 200
    posts = r.json()
    assert isinstance(posts, list) and len(posts) > 0
    assert all(p["userId"] == 1 for p in posts), "Filter should return only userId=1 posts"
    print(f"test_filter_posts_by_user PASSED ({len(posts)} posts returned)")


def test_get_user_email():
    """Drill into a nested field on a single resource."""
    r = requests.get(f"{BASE_URL}/users/1")
    assert r.status_code == 200

    user = r.json()
    assert user["email"] == "Sincere@april.biz", f"Unexpected email: {user['email']}"
    print("test_get_user_email PASSED")


if __name__ == "__main__":
    test_get_single_post()
    test_get_nonexistent_post_returns_404()
    test_create_post()
    test_filter_posts_by_user()
    test_get_user_email()
    print("\nAll API tests passed.")

import pytest
import requests


@pytest.mark.api
class TestGetPosts:
    """Tests for GET /posts endpoint."""

    @pytest.mark.smoke
    def test_get_all_posts_returns_200(self, jsonplaceholder_url):
        response = requests.get(f"{jsonplaceholder_url}/posts")
        assert response.status_code == 200

    def test_get_all_posts_returns_list(self, jsonplaceholder_url):
        response = requests.get(f"{jsonplaceholder_url}/posts")
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 100

    def test_post_has_required_fields(self, jsonplaceholder_url):
        response = requests.get(f"{jsonplaceholder_url}/posts/1")
        data = response.json()
        for field in ["id", "title", "body", "userId"]:
            assert field in data, f"Missing field: {field}"

    def test_post_id_matches_request(self, jsonplaceholder_url):
        response = requests.get(f"{jsonplaceholder_url}/posts/5")
        assert response.json()["id"] == 5

    def test_filter_posts_by_user_id(self, jsonplaceholder_url):
        response = requests.get(
            f"{jsonplaceholder_url}/posts",
            params={"userId": 1}
        )
        posts = response.json()
        assert len(posts) > 0
        assert all(post["userId"] == 1 for post in posts)

    @pytest.mark.negative
    def test_nonexistent_post_returns_404(self, jsonplaceholder_url):
        response = requests.get(f"{jsonplaceholder_url}/posts/9999")
        assert response.status_code == 404


@pytest.mark.api
class TestCreatePost:
    """Tests for POST /posts endpoint."""

    @pytest.mark.smoke
    def test_create_post_returns_201(self, jsonplaceholder_url):
        payload = {"title": "Test", "body": "Test body", "userId": 1}
        response = requests.post(f"{jsonplaceholder_url}/posts", json=payload)
        assert response.status_code == 201

    def test_create_post_returns_id(self, jsonplaceholder_url, sample_post):
        assert "id" in sample_post
        assert sample_post["id"] is not None

    def test_create_post_response_matches_payload(self, jsonplaceholder_url):
        payload = {
            "title": "My Test Title",
            "body": "My test body content",
            "userId": 3
        }
        response = requests.post(f"{jsonplaceholder_url}/posts", json=payload)
        data = response.json()
        assert data["title"] == payload["title"]
        assert data["body"] == payload["body"]
        assert data["userId"] == payload["userId"]

    @pytest.mark.negative
    def test_create_post_with_empty_body_returns_201(self, jsonplaceholder_url):
        # JSONPlaceholder accepts empty body (simulated API behaviour)
        response = requests.post(f"{jsonplaceholder_url}/posts", json={})
        assert response.status_code == 201


@pytest.mark.api
class TestUpdatePost:
    """Tests for PUT /posts endpoint."""

    @pytest.mark.smoke
    def test_update_post_returns_200(self, jsonplaceholder_url):
        payload = {"title": "Updated", "body": "Updated body", "userId": 1}
        response = requests.put(f"{jsonplaceholder_url}/posts/1", json=payload)
        assert response.status_code == 200

    def test_update_post_response_reflects_changes(self, jsonplaceholder_url):
        payload = {
            "title": "Updated Title",
            "body": "Updated body",
            "userId": 1
        }
        response = requests.put(f"{jsonplaceholder_url}/posts/1", json=payload)
        data = response.json()
        assert data["title"] == "Updated Title"

    @pytest.mark.negative
    def test_update_nonexistent_post_returns_500(self, jsonplaceholder_url):
        # JSONPlaceholder returns 500 for nonexistent resource updates
        payload = {"title": "Ghost", "body": "Ghost body", "userId": 1}
        response = requests.put(
            f"{jsonplaceholder_url}/posts/9999",
            json=payload
        )
        assert response.status_code in [404, 500]


@pytest.mark.api
class TestDeletePost:
    """Tests for DELETE /posts endpoint."""

    @pytest.mark.smoke
    def test_delete_post_returns_200(self, jsonplaceholder_url):
        response = requests.delete(f"{jsonplaceholder_url}/posts/1")
        assert response.status_code == 200

    def test_delete_returns_empty_body(self, jsonplaceholder_url):
        response = requests.delete(f"{jsonplaceholder_url}/posts/1")
        assert response.json() == {}


@pytest.mark.api
class TestComments:
    """Tests for /comments endpoint — nested resource pattern."""

    def test_get_comments_by_post_id(self, jsonplaceholder_url):
        response = requests.get(
            f"{jsonplaceholder_url}/comments",
            params={"postId": 1}
        )
        assert response.status_code == 200
        comments = response.json()
        assert len(comments) > 0
        assert all(c["postId"] == 1 for c in comments)

    def test_comment_has_email_field(self, jsonplaceholder_url):
        response = requests.get(
            f"{jsonplaceholder_url}/comments",
            params={"postId": 1}
        )
        for comment in response.json():
            assert "email" in comment

    @pytest.mark.negative
    def test_comments_for_nonexistent_post_returns_empty(self, jsonplaceholder_url):
        response = requests.get(
            f"{jsonplaceholder_url}/comments",
            params={"postId": 9999}
        )
        assert response.status_code == 200
        assert response.json() == []

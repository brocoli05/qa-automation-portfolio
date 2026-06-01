import pytest
import requests


@pytest.mark.api
class TestUserList:
    """Tests for GET /users endpoint."""

    @pytest.mark.smoke
    def test_get_all_users_returns_200(self, jsonplaceholder_url):
        response = requests.get(f"{jsonplaceholder_url}/users")
        assert response.status_code == 200
 
    def test_response_is_json(self, jsonplaceholder_url):
        response = requests.get(f"{jsonplaceholder_url}/users")
        assert response.headers["Content-Type"].startswith("application/json")
 
    def test_returns_ten_users(self, jsonplaceholder_url):
        response = requests.get(f"{jsonplaceholder_url}/users")
        assert len(response.json()) == 10
 
    def test_user_has_required_fields(self, jsonplaceholder_url):
        response = requests.get(f"{jsonplaceholder_url}/users")
        users = response.json()
        for user in users:
            for field in ["id", "name", "username", "email"]:
                assert field in user, f"User missing field: {field}"
 
    def test_user_email_contains_at_symbol(self, jsonplaceholder_url):
        response = requests.get(f"{jsonplaceholder_url}/users")
        for user in response.json():
            assert "@" in user["email"], f"Invalid email: {user['email']}"
 
    def test_user_has_address_and_company(self, jsonplaceholder_url):
        response = requests.get(f"{jsonplaceholder_url}/users")
        for user in response.json():
            assert "address" in user
            assert "company" in user
 
    @pytest.mark.smoke
    def test_get_single_user_returns_200(self, jsonplaceholder_url):
        response = requests.get(f"{jsonplaceholder_url}/users/1")
        assert response.status_code == 200
 
    def test_single_user_id_matches_request(self, jsonplaceholder_url):
        response = requests.get(f"{jsonplaceholder_url}/users/3")
        assert response.json()["id"] == 3
 
    @pytest.mark.negative
    def test_nonexistent_user_returns_404(self, jsonplaceholder_url):
        response = requests.get(f"{jsonplaceholder_url}/users/9999")
        assert response.status_code == 404
 
    @pytest.mark.negative
    def test_invalid_user_id_type_returns_404(self, jsonplaceholder_url):
        response = requests.get(f"{jsonplaceholder_url}/users/abc")
        assert response.status_code == 404
 
 
@pytest.mark.api
class TestCreateUser:
    """Tests for POST /users endpoint."""
 
    @pytest.mark.smoke
    def test_create_user_returns_201(self, jsonplaceholder_url):
        payload = {"name": "Minji Kim", "username": "minjik", "email": "minji@test.com"}
        response = requests.post(f"{jsonplaceholder_url}/users", json=payload)
        assert response.status_code == 201
 
    def test_create_user_response_has_id(self, jsonplaceholder_url):
        payload = {"name": "Test User", "username": "testuser", "email": "test@test.com"}
        response = requests.post(f"{jsonplaceholder_url}/users", json=payload)
        assert "id" in response.json()
 
    def test_create_user_response_matches_payload(self, jsonplaceholder_url):
        payload = {"name": "QA Tester", "username": "qatester", "email": "qa@test.com"}
        response = requests.post(f"{jsonplaceholder_url}/users", json=payload)
        data = response.json()
        assert data["name"] == payload["name"]
        assert data["email"] == payload["email"]
 
    @pytest.mark.negative
    def test_create_user_with_empty_body_returns_201(self, jsonplaceholder_url):
        # JSONPlaceholder accepts empty body — documents expected API behaviour
        response = requests.post(f"{jsonplaceholder_url}/users", json={})
        assert response.status_code == 201
 
 
@pytest.mark.api
class TestUpdateUser:
    """Tests for PUT /users endpoint."""
 
    @pytest.mark.smoke
    def test_update_user_returns_200(self, jsonplaceholder_url):
        payload = {"name": "Updated Name", "email": "updated@test.com"}
        response = requests.put(f"{jsonplaceholder_url}/users/1", json=payload)
        assert response.status_code == 200
 
    def test_update_user_response_reflects_changes(self, jsonplaceholder_url):
        payload = {"name": "Changed Name"}
        response = requests.put(f"{jsonplaceholder_url}/users/1", json=payload)
        assert response.json()["name"] == "Changed Name"
 
    def test_patch_user_returns_200(self, jsonplaceholder_url):
        response = requests.patch(
            f"{jsonplaceholder_url}/users/1",
            json={"name": "Patched Name"}
        )
        assert response.status_code == 200
 
    @pytest.mark.negative
    def test_update_nonexistent_user_returns_error(self, jsonplaceholder_url):
        payload = {"name": "Ghost User"}
        response = requests.put(f"{jsonplaceholder_url}/users/9999", json=payload)
        assert response.status_code in [404, 500]
 
 
@pytest.mark.api
class TestDeleteUser:
    """Tests for DELETE /users endpoint."""
 
    @pytest.mark.smoke
    def test_delete_user_returns_200(self, jsonplaceholder_url):
        response = requests.delete(f"{jsonplaceholder_url}/users/1")
        assert response.status_code == 200
 
    def test_delete_returns_empty_body(self, jsonplaceholder_url):
        response = requests.delete(f"{jsonplaceholder_url}/users/1")
        assert response.json() == {}
 
import pytest
import requests


# Base URL
@pytest.fixture(scope="session")
def jsonplaceholder_url():
    return "https://jsonplaceholder.typicode.com"


# Shared Data Fixtures
@pytest.fixture(scope="session")
def sample_post(jsonplaceholder_url):
    """Creates a post once and reuses across tests."""
    payload = {
        "title": "QA Automation Test Post",
        "body": "This post was created by a pytest fixture.",
        "userId": 1
    }
    response = requests.post(f"{jsonplaceholder_url}/posts", json=payload)
    return response.json()
 
 
@pytest.fixture(scope="session")
def sample_user(jsonplaceholder_url):
    """Creates a user once and reuses across tests."""
    payload = {
        "name": "QA Test User",
        "username": "qatestuser",
        "email": "qatest@portfolio.com"
    }
    response = requests.post(f"{jsonplaceholder_url}/users", json=payload)
    return response.json()
# QA Automation Portfolio

A pytest-based test automation suite built to demonstrate REST API testing skills using industry-standard tools and patterns.

---

## Overview

This project covers two public REST APIs with a focus on real-world test scenarios: happy path validation, negative/error cases, response schema checks, and data integrity assertions.

| Suite | Tool | Status |
|---|---|---|
| API Tests | pytest + requests | ✅ 38 passing |
| UI Tests | Selenium + POM | 🚧 In Progress |

---

## Tech Stack

| Purpose | Tool |
|---|---|
| Test framework | pytest |
| API requests | requests |
| Reporting | pytest-html |
| CI/CD | GitHub Actions |

---

## Project Structure

```
qa-automation-portfolio/
├── api_tests/
│   ├── conftest.py       # Session-scoped fixtures (base URLs, shared test data)
│   ├── test_auth.py      # User CRUD: GET, POST, PUT, PATCH, DELETE
│   └── test_posts.py     # Posts and Comments: CRUD + nested resource filtering
├── ui_tests/             # In progress — Selenium WebDriver + POM
├── reports/              # Auto-generated HTML test reports (gitignored)
├── .github/
│   └── workflows/
│       └── test.yml      # CI: runs API tests on every push
├── pytest.ini
└── requirements.txt
```

---

## Test Strategy

### Why these two APIs?

**JSONPlaceholder** (`jsonplaceholder.typicode.com`) is a stable, read-only REST API that simulates real CRUD operations across multiple resource types. It lets me demonstrate testing patterns without relying on an internal service.

Tests are structured around three question:
1. Does the endpoint return the right status code?
2. Does the response schema contain expected fields?
3. Does the API handle invalid input correctly?

### Test categories

| Marker | Purpose | Count |
|---|---|---|
| `@pytest.mark.api` | All API tests | 38 |
| `@pytest.mark.smoke` | Critical path — run first to catch major breakage | 10 |
| `@pytest.mark.negative` | Error handling — invalid input, missing fields, nonexistent resources | 11 |

### What's covered

**`test_auth.py` — User resource**

| Class | Scenarios covered |
|---|---|
| `TestGetUsers` | List all users, single user by ID, field schema validation, email format, 404 for nonexistent ID |
| `TestCreateUser` | 201 on valid payload, ID assigned in response, response matches request body |
| `TestUpdateUser` | PUT returns 200, response reflects changes, PATCH supported |
| `TestDeleteUser` | DELETE returns 200, empty response body |

**`test_posts.py` — Posts and Comments**

| Class | Scenarios covered |
|---|---|
| `TestGetPosts` | List all posts, filter by userId, single post fields, 404 for nonexistent post |
| `TestCreatePost` | 201 on valid payload, response matches payload, empty body behaviour documented |
| `TestUpdatePost` | PUT returns 200, response reflects changes, error on nonexistent resource |
| `TestDeletePost` | DELETE returns 200, empty response body |
| `TestComments` | Filter comments by postId, empty result for nonexistent postId |

---

## Getting Started

### Prerequisites

- Python 3.10+

### Installation

```bash
git clone https://github.com/brocoli05/qa-automation-portfolio.git
cd qa-automation-portfolio
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Run Tests

```bash
# All API tests
pytest api_tests/ -v

# Smoke tests only (fastest — run these first)
pytest -m smoke -v

# Negative/error case tests only
pytest -m negative -v

# With HTML report
pytest api_tests/ -v --html=reports/report.html
```

---

## CI/CD

GitHub Actions runs automatically on every push and pull request to `main`.

- Runs all `api_tests/` on push
- Runs smoke tests as a separate job for fast feedback
- Test report uploaded as a build artifact — accessible from the Actions tab

---

## Sample Report

HTML reports are auto-generated after each run via `pytest-html`.
Download the latest report from the [Actions tab](https://github.com/brocoli05/qa-automation-portfolio/actions) under `api-test-report` artifact.

---

## Roadmap

- [x] API test suite — Users and Posts (JSONPlaceholder)
- [ ] UI test suite — Selenium WebDriver with Page Object Model
- [ ] Parameterized tests with `@pytest.mark.parametrize`
- [ ] Response time assertions

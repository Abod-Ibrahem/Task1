from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_note():
    response = client.post(
        "/notes",
        json={
            "title": "Test Note",
            "content": "Test Content"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Test Note"
    assert data["content"] == "Test Content"


def test_list_notes():
    response = client.get("/notes")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_missing_note():
    response = client.get("/notes/999999")

    assert response.status_code == 404
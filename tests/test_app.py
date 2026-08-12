def test_root_redirects_to_static(client):
    response = client.get("/")

    assert response.status_code == 307
    assert response.headers["location"] == "/static/index.html"


def test_get_activities_returns_activity_list(client):
    response = client.get("/activities")

    assert response.status_code == 200
    assert "Chess Club" in response.json()
    assert response.json()["Chess Club"]["description"] == "Learn strategies and compete in chess tournaments"


def test_signup_for_activity_success(client):
    response = client.post("/activities/Chess%20Club/signup?email=test@example.com")

    assert response.status_code == 200
    assert response.json() == {"message": "Signed up test@example.com for Chess Club"}

    activity_response = client.get("/activities")
    assert "test@example.com" in activity_response.json()["Chess Club"]["participants"]


def test_signup_duplicate_returns_400(client):
    response = client.post("/activities/Chess%20Club/signup?email=michael@mergington.edu")

    assert response.status_code == 400
    assert response.json()["detail"] == "Student is already signed up for this activity"


def test_remove_participant_success(client):
    response = client.delete("/activities/Chess%20Club/participants?email=michael@mergington.edu")

    assert response.status_code == 200
    assert response.json() == {"message": "Removed michael@mergington.edu from Chess Club"}

    activity_response = client.get("/activities")
    assert "michael@mergington.edu" not in activity_response.json()["Chess Club"]["participants"]


def test_remove_nonexistent_participant_returns_404(client):
    response = client.delete("/activities/Chess%20Club/participants?email=unknown@example.com")

    assert response.status_code == 404
    assert response.json()["detail"] == "Participant not found for this activity"

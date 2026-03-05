def test_get_activities_returns_seeded_activity_map(client):
    # Arrange
    path = "/activities"

    # Act
    response = client.get(path)
    payload = response.json()

    # Assert
    assert response.status_code == 200
    assert isinstance(payload, dict)
    assert len(payload) == 9
    assert "Basketball" in payload
    assert "participants" in payload["Basketball"]

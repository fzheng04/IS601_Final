from tests.integration.test_calculation_routes import (
    register_and_login,
)


def test_statistics_route(client_and_db):
    client, db = client_and_db
    headers = register_and_login(client)

    calculations = [
        {"a": 10, "b": 5, "type": "add"},
        {"a": 20, "b": 5, "type": "add"},
        {"a": 4, "b": 5, "type": "multiply"},
    ]

    for calculation in calculations:
        response = client.post(
            "/calculations",
            json=calculation,
            headers=headers,
        )

        assert response.status_code == 201

    response = client.get(
        "/calculations/statistics",
        headers=headers,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_calculations"] == 3
    assert data["average_result"] == 20
    assert data["most_used_operation"] == "add"
    assert data["unique_operations"] == 2
    assert data["operation_counts"] == {
        "add": 2,
        "subtract": 0,
        "multiply": 1,
        "divide": 0,
    }


def test_empty_statistics(client_and_db):
    client, db = client_and_db
    headers = register_and_login(client)

    response = client.get(
        "/calculations/statistics",
        headers=headers,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_calculations"] == 0
    assert data["average_result"] is None
    assert data["most_used_operation"] is None
    assert data["unique_operations"] == 0
    assert sum(data["operation_counts"].values()) == 0


def test_statistics_after_edit(client_and_db):
    client, db = client_and_db
    headers = register_and_login(client)

    response = client.post(
        "/calculations",
        json={"a": 10, "b": 5, "type": "add"},
        headers=headers,
    )

    assert response.status_code == 201
    calculation_id = response.json()["id"]

    response = client.put(
        f"/calculations/{calculation_id}",
        json={"a": 10, "b": 5, "type": "multiply"},
        headers=headers,
    )

    assert response.status_code == 200

    response = client.get(
        "/calculations/statistics",
        headers=headers,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_calculations"] == 1
    assert data["average_result"] == 50
    assert data["most_used_operation"] == "multiply"
    assert data["operation_counts"]["add"] == 0
    assert data["operation_counts"]["multiply"] == 1


def test_statistics_after_delete(client_and_db):
    client, db = client_and_db
    headers = register_and_login(client)

    response = client.post(
        "/calculations",
        json={"a": 10, "b": 5, "type": "add"},
        headers=headers,
    )

    assert response.status_code == 201
    calculation_id = response.json()["id"]

    response = client.delete(
        f"/calculations/{calculation_id}",
        headers=headers,
    )

    assert response.status_code == 204

    response = client.get(
        "/calculations/statistics",
        headers=headers,
    )

    assert response.status_code == 200
    assert response.json()["total_calculations"] == 0
    assert response.json()["average_result"] is None

def test_unauthorized_statistics(client_and_db):
    client, db = client_and_db

    response = client.get("/calculations/statistics")

    assert response.status_code == 401


def test_statistics_invalid_token(client_and_db):
    client, db = client_and_db

    response = client.get(
        "/calculations/statistics",
        headers={"Authorization": "Bearer invalid-token"},
    )

    assert response.status_code == 401


def test_statistics_user_isolation(client_and_db):
    client, db = client_and_db

    user1 = register_and_login(client)
    user2 = register_and_login(client)

    response = client.post(
        "/calculations",
        json={"a": 10, "b": 5, "type": "add"},
        headers=user1,
    )

    assert response.status_code == 201

    response = client.post(
        "/calculations",
        json={"a": 20, "b": 5, "type": "multiply"},
        headers=user2,
    )

    assert response.status_code == 201

    response = client.get(
        "/calculations/statistics",
        headers=user1,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_calculations"] == 1
    assert data["average_result"] == 15
    assert data["operation_counts"]["add"] == 1
    assert data["operation_counts"]["multiply"] == 0

    response = client.get(
        "/calculations/statistics",
        headers=user2,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_calculations"] == 1
    assert data["average_result"] == 100
    assert data["operation_counts"]["add"] == 0
    assert data["operation_counts"]["multiply"] == 1
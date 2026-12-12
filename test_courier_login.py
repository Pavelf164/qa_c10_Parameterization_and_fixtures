# test_courier_login.py
import pytest

@pytest.mark.parametrize(
    "payload,expected_status,expected_key",
    [
        ({"login": "valid_user", "password": "valid_pass"}, 200, "id"),
        ({"password": "valid_pass"}, 400, "message"),
        ({"login": "valid_user"}, 400, "message"),
        ({"login": "wrong", "password": "wrong"}, 401, "message"),
    ],
    ids=["valid-credentials", "missing-login", "missing-password", "unknown-courier"]
)
def test_login_scenarios(client, payload, expected_status, expected_key):
    # client — это TestClient из conftest.py. Он сам знает, куда стучаться.
    # Ему не нужен URL, ему нужно только приложение (app).
    
    response = client.post("/api/v1/couriers/login", json=payload)
    
    assert response.status_code == expected_status
    data = response.json()
    
    if expected_status == 200:
        assert "id" in data
    else:
        assert "message" in data
from fastapi.testclient import TestClient


def test_company_crud_flow(client: TestClient, auth_headers: dict[str, str]) -> None:
    create_response = client.post(
        "/api/v1/companies/",
        headers=auth_headers,
        json={
            "name": "SunGrid Ghana",
            "stakeholder_type": "Utility",
            "sector": "Solar",
            "contact_name": "Kojo Boateng",
            "contact_email": "kojo@sungrid.com",
            "contact_phone": "+233200000001",
            "country": "Ghana",
            "notes": "Priority utility partner for mini-grid survey rollout.",
            "is_active": True,
        },
    )

    assert create_response.status_code == 201
    company_id = create_response.json()["id"]

    list_response = client.get("/api/v1/companies/?search=SunGrid", headers=auth_headers)
    assert list_response.status_code == 200
    assert len(list_response.json()) == 1

    update_response = client.put(
        f"/api/v1/companies/{company_id}",
        headers=auth_headers,
        json={"sector": "Solar and Storage", "is_active": False},
    )

    assert update_response.status_code == 200
    assert update_response.json()["sector"] == "Solar and Storage"
    assert update_response.json()["is_active"] is False

    delete_response = client.delete(f"/api/v1/companies/{company_id}", headers=auth_headers)
    assert delete_response.status_code == 204

    get_response = client.get(f"/api/v1/companies/{company_id}", headers=auth_headers)
    assert get_response.status_code == 404


def test_companies_require_authentication(client: TestClient) -> None:
    response = client.get("/api/v1/companies/")
    assert response.status_code == 401

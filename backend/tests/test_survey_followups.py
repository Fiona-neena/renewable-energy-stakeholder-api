from datetime import date, timedelta

from fastapi.testclient import TestClient


def test_followup_crud_and_filters(client: TestClient, auth_headers: dict[str, str]) -> None:
    company_response = client.post(
        "/api/v1/companies/",
        headers=auth_headers,
        json={
            "name": "WindReach Kenya",
            "stakeholder_type": "Developer",
            "sector": "Wind",
            "contact_name": "Njeri Kamau",
            "contact_email": "njeri@windreach.africa",
            "contact_phone": "+254700000001",
            "country": "Kenya",
            "notes": "Needs a survey reminder before the policy roundtable.",
            "is_active": True,
        },
    )
    company_id = company_response.json()["id"]

    create_followup_response = client.post(
        "/api/v1/survey-followups/",
        headers=auth_headers,
        json={
            "company_id": company_id,
            "survey_name": "Renewable Developer Adoption Survey",
            "status": "awaiting_response",
            "assigned_to": "Field Team A",
            "due_date": str(date.today() - timedelta(days=1)),
            "notes": "Waiting on final answers about financing constraints.",
            "response_received": False,
        },
    )

    assert create_followup_response.status_code == 201
    followup_id = create_followup_response.json()["id"]

    filtered_response = client.get(
        f"/api/v1/survey-followups/?company_id={company_id}&status=awaiting_response&overdue_only=true",
        headers=auth_headers,
    )
    assert filtered_response.status_code == 200
    assert len(filtered_response.json()) == 1

    update_response = client.put(
        f"/api/v1/survey-followups/{followup_id}",
        headers=auth_headers,
        json={
            "status": "completed",
            "response_received": True,
            "notes": "Survey response captured and handed to analytics.",
        },
    )

    assert update_response.status_code == 200
    payload = update_response.json()
    assert payload["status"] == "completed"
    assert payload["response_received"] is True
    assert payload["response_received_at"] is not None

    delete_response = client.delete(
        f"/api/v1/survey-followups/{followup_id}",
        headers=auth_headers,
    )
    assert delete_response.status_code == 204

    get_response = client.get(f"/api/v1/survey-followups/{followup_id}", headers=auth_headers)
    assert get_response.status_code == 404

import pytest
from django.urls import reverse
from django.contrib.auth.models import User


@pytest.mark.django_db
def test_athlete_list_view(client):
    user = User.objects.create_user(username="testuser", password="password123")
    client.force_login(user)

    url = reverse("athlete_list")
    response = client.get(url)
    assert response.status_code == 200
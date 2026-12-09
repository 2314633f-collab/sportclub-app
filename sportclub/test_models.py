import pytest
from .models import Athlete


@pytest.mark.django_db
def test_create_athlete():
    athlete = Athlete.objects.create(
        surname="Ismatillayev",
        name="Bekzodbek",
        sport="futbol",
        age=16
    )
    assert athlete.name == "Bekzodbek"
    assert athlete.sport == "futbol"
    assert athlete.age == 16
from unittest.mock import patch

from pyact.horns import HornsService
from pyact.animals import Animal, AnimalService


@patch.object(AnimalService, "get_animals")
def test_get_average_animals_horns_uses_service_filter(get_animals_mock):
    mocked_animals = [
        Animal(species="ibex", count=3, has_horn=True, horn_length=9),
        Animal(species="oryx", count=6, has_horn=True, horn_length=15),
    ]

    get_animals_mock.return_value = mocked_animals

    result = HornsService().get_average_animals_horns()

    assert result == 12
    get_animals_mock.assert_called_once_with(has_horns=True)

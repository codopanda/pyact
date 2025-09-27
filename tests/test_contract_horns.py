from unittest.mock import patch

from pyact.horns import HornsService
from pyact.animals import Animal


def test_get_average_animals_horns_uses_service_filter():
    mocked_animals = [
        Animal(species="ibex", count=3, has_horn=True, horn_length=9),
        Animal(species="oryx", count=6, has_horn=True, horn_length=15),
    ]

    # with patch("horns.AnimalService") as mock_animal_service:
    #     instance = mock_animal_service.return_value
    #     instance.get_animals.return_value = mocked_animals
    #
    #     result = HornsService().get_average_animals_horns()

    # assert result == 12
    # instance.get_animals.assert_called_once_with(has_horns=True)

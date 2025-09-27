# Consuer, uses Animals Service, but doesn't want to care about the implementation detail of how Animals are stored
from pyact.animals import Animal, AnimalService


class HornsService:

    def __init__(self):
        pass

    def get_average_animals_horns(self) -> float:
        animals_with_horns = AnimalService().get_animals(has_horns=True)
        return _calculate_average_horns(animals_with_horns)


# Functional business logic
def _calculate_average_horns(animals_with_horns: list[Animal]) -> float:
    total_horn_size = sum(animal.horn_length for animal in animals_with_horns)
    total_animal_types = len(animals_with_horns)
    return total_horn_size / total_animal_types


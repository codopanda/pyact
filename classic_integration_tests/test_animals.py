from pyact.animals import AnimalService


def test_get_animals_returns_seed_data():
    service = AnimalService()

    animals = service.get_animals()

    assert len(animals) == 5
    assert {animal.species for animal in animals} == {
        "highland_cow",
        "mountain_goat",
        "white_rhinoceros",
        "forest_buffalo",
        "desert_jackrabbit",
    }


def test_get_animals_filters_on_horns():
    service = AnimalService()

    animals_with_horns = service.get_animals(has_horns=True)
    animals_without_horns = service.get_animals(has_horns=False)

    assert all(animal.has_horn for animal in animals_with_horns)
    assert not any(animal.has_horn for animal in animals_without_horns)
    assert {animal.species for animal in animals_without_horns} == {"desert_jackrabbit"}

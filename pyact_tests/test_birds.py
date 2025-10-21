"""The classic tests for the BirdsService remain the same, as there is no contract other than with the db to be fulfilled.
However, the BirdService additionally needs to fulfill contracts created by the Colors
"""
from pyact import pyact
from pyact.birds import Bird, BirdService
from unittest.mock import patch


@patch("pyact.birds.get_from_db", return_value=[
    Bird(species="peregrine_falcon", count=5, wingspan_cm=110, colors=["gray", "white"]),
    Bird(species="whooping_crane", count=3, wingspan_cm=230, colors=["white", "black"]),
    Bird(species="ruby_throated_hummingbird", count=18, wingspan_cm=11, colors=["green", "red"]),
])
def test_get_birds_filters_on_wingspan(get_from_db_mock):
    service = BirdService()

    large_wingspan_birds = service.get_birds(min_wingspan=200)
    small_wingspan_birds = service.get_birds(max_wingspan=50)

    assert all(bird.wingspan_cm >= 200 for bird in large_wingspan_birds)
    assert all(bird.wingspan_cm <= 50 for bird in small_wingspan_birds)
    assert {bird.species for bird in small_wingspan_birds} == {"ruby_throated_hummingbird"}

# We can also do a full integration test with a test db, but it was left out to simplify the example

# Additionally we add a contract verification test
@pyact.validation(
    thing_to_validate="BirdsService.get_birds",
    given="There are birds with wingspans above and below 50",
    upon_receiving={"max_wingspan":50},
    will_respond_with=[
        Bird(species="ruby_throated_hummingbird", count=18, wingspan_cm=11, colors=["green", "red"])
    ],
)
# Seetup birds with wingspans above and below 50 including the ruby_throated_hummingbird
@patch("pyact.birds.get_from_db", return_value=[
    Bird(species="peregrine_falcon", count=5, wingspan_cm=110, colors=["gray", "white"]),
    Bird(species="whooping_crane", count=3, wingspan_cm=230, colors=["white", "black"]),
    Bird(species="ruby_throated_hummingbird", count=18, wingspan_cm=11, colors=["green", "red"]),
])
def test_get_small_birds_by_color_count_filters_by_wingspan(get_from_db_mock, upon_receiving, will_respond_with):
    service = BirdService()

    small_wingspan_birds = service.get_birds(**upon_receiving)
    assert will_respond_with == small_wingspan_birds


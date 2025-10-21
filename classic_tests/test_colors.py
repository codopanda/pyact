"""The BirdColorsService depends on the BirdsService, the deeper the mock, the more well tested the code paths are.
"""
from pyact.birds import Bird
from pyact.colors import BirdColorsService
from unittest.mock import patch

# This is the typical integration test with mocks, however note that we are
# mocking the output of get_birds, we're just trusting that the BirdsService
# will return small birds. If BirdsService get_birds breaks during a refactor,
# our test would never catch it.
@patch("pyact.colors.BirdService.get_birds", return_value=[
    Bird(species="ruby_throated_hummingbird", count=18, wingspan_cm=11, colors=["green", "red"]),
])
def test_get_small_birds_by_color_count_filters_by_wingspan(get_birds_mock):
    service = BirdColorsService()

    red_birds = service.get_small_birds_by_color_count("red")
    blue_birds = service.get_small_birds_by_color_count("blue")

    assert red_birds == 18
    assert blue_birds == 0


# In order to do a more through test, we can do a deeper integegration test
# and patch the db itself. Now we're actually testing that birds get filtered out.
# However by doing so we've coupled our BirdColorsService test to an implementation detail of the BirdService
@patch("pyact.birds.get_from_db", return_value=[
    Bird(species="peregrine_falcon", count=5, wingspan_cm=110, colors=["gray", "white"]),
    Bird(species="ruby_throated_hummingbird", count=18, wingspan_cm=11, colors=["green", "red"]),
])
def test_get_small_birds_by_color_count_filters_by_wingspan_deeper_integration(get_from_db_mock):
    service = BirdColorsService()

    red_birds = service.get_small_birds_by_color_count("red")
    blue_birds = service.get_small_birds_by_color_count("blue")

    assert red_birds == 18
    assert blue_birds == 0


# We can also do an even more thorough integration test but that would require a test db and was left out

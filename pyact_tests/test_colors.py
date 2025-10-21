"""The BirdColorsService depends on the BirdsService but instead of deeper mocks to
cover our code path, we create a contract. Then it's up to the BirdsService to fulfill
the contract.
"""
from pyact.birds import Bird
from pyact.colors import BirdColorsService
from pyact.pyact import pyact

# This is the typical integration test with mocks, however note that we are
# mocking the output of get_birds, we're just trusting that the BirdsService
# will return small birds. If BirdsService get_birds breaks during a refactor,
# our test would never catch it.
# In the pact version of
@pyact(
    thing_to_mock="BirdsService.get_birds",
    given="There are birds with wingspans above and below 50",
    upon_receiving={"max_wingspan":50},
    will_respond_with=[
        Bird(species="ruby_throated_hummingbird", count=18, wingspan_cm=11, colors=["green", "red"])
    ],
)
def test_get_small_birds_by_color_count_filters_by_wingspan():
    service = BirdColorsService()

    red_birds = service.get_small_birds_by_color_count("red")
    blue_birds = service.get_small_birds_by_color_count("blue")

    assert red_birds == 18
    assert blue_birds == 0


# The deeper integration test is not needed, because the logic is covered by a contract
# for which the BirdsService has the burden of fulfilling.
"""
# In order to do a more through test, we can do a deeper integegration test
# and patch the db itself. Now we're actually testing that birds get filtered out.
# However by doing so we've coupled our BirdColorsService test to an implementation detail of the BirdService
@patch("pyact.birds.get_from_db", returns=[
    Bird(species="peregrine_falcon", count=5, wingspan_cm=110, colors=["gray", "white"]),
    Bird(species="ruby_throated_hummingbird", count=18, wingspan_cm=11, colors=["green", "red"]),
])
def test_get_small_birds_by_color_count_filters_by_wingspan_deeper_integration():
    service = BirdColorsService()

    red_birds = service.get_small_birds_by_color_count("red")
    blue_birds = service.get_small_birds_by_color_count("blue")

    assert red_birds == 18
    assert blue_birds == 0


# We can also do an even more thorough integration test but that would require a test db and was left out
"""

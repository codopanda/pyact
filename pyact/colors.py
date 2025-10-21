"""The Consumer which uses the BirdsService but doesn't care about the implementation detail of how Birds are stored"""

from pyact.birds import BirdService


class BirdColorsService:
    def get_small_birds_by_color_count(self, color: str) -> int:
        birds = BirdService().get_birds(max_wingspan=50)
        return sum(bird.count for bird in birds if color in bird.colors)

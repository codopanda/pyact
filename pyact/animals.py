# Producer, provides an "API" into animals database
# And returns data about horns
# database call

from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Animal:
    species: str
    count: int
    has_horn: bool
    horn_length: int


class AnimalService:

    def __init__(self):
        self.animals: List[Animal] = [
            Animal(species="highland_cow", count=12, has_horn=True, horn_length=28),
            Animal(species="mountain_goat", count=7, has_horn=True, horn_length=10),
            Animal(species="white_rhinoceros", count=2, has_horn=True, horn_length=36),
            Animal(species="forest_buffalo", count=5, has_horn=True, horn_length=18),
            Animal(species="desert_jackrabbit", count=9, has_horn=False, horn_length=0),
        ]

    def get_animals(self, has_horns: Optional[bool] = None) -> List[Animal]:
        if has_horns is None:
            return list(self.animals)
        return [animal for animal in self.animals if animal.has_horn is has_horns]

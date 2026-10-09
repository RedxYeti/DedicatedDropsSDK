from mods_base import SETTINGS_DIR, BoolOption
from .all_drops import all_drops
from random import Random, randrange
from . import seed_system
from typing import Any

oidRandomizer = BoolOption(
    "Randomize Drops",
    False,
    "On",
    "Off"
)

version0 = seed_system.SeedFormat(
    version=0, format_string="xxxxx-xxxxx", seed_options=()
)

RANDOMIZER_DICT = {}

class DedicatedDropsSeed(seed_system.Seed):
    seeds_file = SETTINGS_DIR / "Dedicated Drops Seeds.txt"
    seed_formats = (version0,)

    random: Random

    def enable(self) -> None:
        self.random = Random(self.data)

        global RANDOMIZER_DICT
        RANDOMIZER_DICT = {}

        current_drop_list = [item for drops in all_drops.values() for item in drops]
        for enemy, drops in all_drops.items():
            RANDOMIZER_DICT[enemy] = {}
            for item in drops:
                picked_item = current_drop_list.pop(self.random.randrange(len(current_drop_list)))
                RANDOMIZER_DICT[enemy][item] = picked_item


def get_randomizer_value() -> bool:
    return oidRandomizer.value

def get_new_drop(enemy_balance,dropped_item) -> str:
    return RANDOMIZER_DICT[enemy_balance][dropped_item]
from mods_base import SETTINGS_DIR, BoolOption
from unrealsdk import load_package, find_object
from .all_drops import all_drops
from .missions import all_missions
from random import Random, randrange
from . import seed_system
from typing import Any

oidRandomizer = BoolOption(
    "Randomize Drops",
    False,
    "On",
    "Off"
)

oidLootRando = seed_system.BoolSeedOption(
    "Discount Loot Rando",
    False,
    "On",
    "Off"
)

version0 = seed_system.SeedFormat(
    version=0, format_string="xxxxx-xxxxx", seed_options=[oidLootRando]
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

        if not self.options[oidLootRando]:
            current_drop_list = [item for drops in all_drops.values() for item in drops]
            for enemy, drops in all_drops.items():
                RANDOMIZER_DICT[enemy] = {}
                for item in drops:
                    picked_item = current_drop_list.pop(self.random.randrange(len(current_drop_list)))
                    RANDOMIZER_DICT[enemy][item] = picked_item

        else:
            current_drop_list = [item for drops in all_drops.values() for item in drops if item != 'DedicatedDropsPools.Pools.Legendary.Pool_Legendary_All']
            all_locations = []
            for enemy, drops in all_drops.items():
                RANDOMIZER_DICT[enemy] = "dud"
                all_locations.append(enemy)
            for mission in all_missions:
                RANDOMIZER_DICT[mission.mission_path] = "dud"
                all_locations.append(mission.mission_path)
            print(f"num items: {len(current_drop_list)}")
            print(f"num locations: {len(all_locations)}")


            while len(current_drop_list):
                picked_item = current_drop_list.pop(self.random.randrange(len(current_drop_list)))
                picked_location = all_locations.pop(self.random.randrange(len(all_locations)))
                if picked_location in all_drops.keys():
                    print(picked_location)
                RANDOMIZER_DICT[picked_location] = picked_item

            load_package('DedicatedDropsWeapons')
            load_package('DedicatedDropsGear')
            load_package('DedicatedDropsPools')
            load_package('DedicatedDropsRando')
            load_package('gd_itempools_custom')
            dud_object = find_object('ItemPoolDefinition', 'DedicatedDropsRando.ItemPools.DudPool').BalancedItems[0].InvBalanceDefinition
            for mission in all_missions:
                current_mission =  find_object("MissionDefinition", mission.mission_path)
                rewards = [None, None, None, None, None]
                if RANDOMIZER_DICT[mission.mission_path] != "dud":
                    drop = find_object("ItemPoolDefinition", RANDOMIZER_DICT[mission.mission_path]).BalancedItems[0].InvBalanceDefinition
                    
                    for i in range(mission.num_drops):
                        rewards[i] = drop

                    current_mission.ItemRewards = rewards
                else:
                    rewards[0] = dud_object
                    current_mission.ItemRewards = rewards

                    


def get_randomizer_value() -> bool:
    return oidRandomizer.value

def get_current_seed():
    return DedicatedDropsSeed.current_seed

def get_loot_rando():
    return DedicatedDropsSeed.current_seed.options[oidLootRando]

def get_new_drop(enemy_balance,dropped_item) -> str:
    return RANDOMIZER_DICT[enemy_balance][dropped_item]

def get_randomizer_dict():
    return RANDOMIZER_DICT

#todo
#add mission resets on mod enable
#make specific package load function
#skar/Slither/Rakkinishu drops
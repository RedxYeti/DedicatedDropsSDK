from mods_base import SETTINGS_DIR, BoolOption, HiddenOption
from unrealsdk import load_package, find_object, make_struct
from .all_drops import all_drops
from .missions import all_missions
from .items import all_items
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
    "Off",
    description="Include side quests and a few extra drops."
)

oidHintType = seed_system.BoolSeedOption(
    "Hint Type",
    False,
    "Spoiler",
    "Vague",
    description="Choose if item hints show item names or just descriptions."
)

version0 = seed_system.SeedFormat(
    version=0, format_string="xxxxx-xxxxx", seed_options=[oidLootRando, oidHintType]
)

RANDOMIZER_DICT = {}
HIDDEN_OPTIONS = []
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
            #current_drop_list = [item for drops in all_drops.values() for item in drops if item != 'DedicatedDropsPools.Pools.Legendary.Pool_Legendary_All']
            #current_drop_list.sort()
            #for item in current_drop_list:
            #    print(f'ItemData("{item}", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),')

            gd_globals = find_object('GlobalsDefinition', 'gd_globals.General.Globals')
            new_rarity = make_struct('RarityLevelColor')
            new_rarity.Color.R = 255
            new_rarity.Color.G = 128
            new_rarity.Color.B = 128
            new_rarity.MinLevel = 800
            new_rarity.MaxLevel = 800
            new_rarity.DropLifeSpanType = 2

            gd_globals.RarityLevelColors.append(new_rarity)
            
            current_drop_list = [item for item in all_items]

            all_locations = []
            for enemy, drops in all_drops.items():
                RANDOMIZER_DICT[enemy] = "dud"
                all_locations.append(enemy)
            for mission in all_missions:
                RANDOMIZER_DICT[mission.mission_path] = "dud"
                all_locations.append(mission.mission_path)
            print(f"num items: {len(current_drop_list)}")
            print(f"num locations: {len(all_locations)}")


            HIDDEN_OPTIONS = []
            from .missions import get_num_drops
            while len(current_drop_list):
                picked_item = current_drop_list.pop(self.random.randrange(len(current_drop_list)))
                load_package(picked_item.item_path)
                pool = find_object("Object", picked_item.item_path)
                pool.ObjectFlags |= 0x4000
                
                for item in pool.BalancedItems:
                    item.InvBalanceDefinition.ObjectFlags |= 0x4000


                picked_location = all_locations.pop(self.random.randrange(len(all_locations)))
                if picked_item.item_path == "DedicatedDropsRando.Artifacts.Pool_Shock_Artifact":
                    print(picked_location)
                RANDOMIZER_DICT[picked_location] = picked_item
                #if get_num_drops(picked_location):
                #    option_value = {
                #        "picked_item_path": picked_item.item_path,
                #        "picked_item_name": picked_item.item_name,
                #        "is_unlocked": False
                #    }
#
                #else:
                #    option_value = {
                #        "picked_item_path": picked_item.item_path,
                #        "picked_item_name": picked_item.item_name,
                #        "is_unlocked": False
                #    }
#
                #new_option = HiddenOption(picked_location, option_value)
                #HIDDEN_OPTIONS.append(new_option)


            load_package('DedicatedDropsWeapons')
            load_package('DedicatedDropsGear')
            load_package('DedicatedDropsPools')
            load_package('DedicatedDropsRando')
            load_package('gd_itempools_custom')
            load_package('dlc3_gd_CommandDecks')
            dud_object = find_object('ItemPoolDefinition', 'DedicatedDropsRando.Dud.DudPool').BalancedItems[0].InvBalanceDefinition
            for mission in all_missions:
                current_mission =  find_object("MissionDefinition", mission.mission_path)
                rewards = [None, None, None, None, None]
                if RANDOMIZER_DICT[mission.mission_path] != "dud":
                    load_package(RANDOMIZER_DICT[mission.mission_path].item_path)
                    drop = find_object("ItemPoolDefinition", RANDOMIZER_DICT[mission.mission_path].item_path).BalancedItems
                    if not drop:
                        print(RANDOMIZER_DICT[mission.mission_path].item_path)
                    if RANDOMIZER_DICT[mission.mission_path].hint_suffix in ["Class Mod", "Artifact"]:
                        rewards[0] = None
                        rewards[1] = drop[0].InvBalanceDefinition
                        rewards[2] = drop[1].InvBalanceDefinition
                        rewards[3] = drop[2].InvBalanceDefinition
                        rewards[4] = drop[3].InvBalanceDefinition
                    else:
                        rewards[0] = drop[0].InvBalanceDefinition

                    current_mission.ItemRewards = rewards
                else:
                    rewards[0] = dud_object
                    current_mission.ItemRewards = rewards           

def get_hidden_options():
    return HIDDEN_OPTIONS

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
#mission dependencies on rando enable

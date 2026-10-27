from mods_base import SETTINGS_DIR, BoolOption, HiddenOption
from unrealsdk import load_package, find_object, make_struct,find_all
from .all_drops import all_drops
from .missions import all_missions
from .items import all_items
from random import Random, randrange
from . import seed_system
from typing import Any

from .missions import all_missions, CIRCLE_MISSIONS, DUTY_MISSIONS, UNDERDOME_MISSIONS, CLAPTRAP_MISSIONS

oidRandomizer = BoolOption(
    "Randomize Drops",
    False,
    "On",
    "Off"
)

oidLootRando = seed_system.BoolSeedOption(
    "Loot Randomizer",
    False,
    "On",
    "Off",
    description="Include side quests and a few extra drops."
)

oidUnderdome = seed_system.BoolSeedOption(
    "Underdome (5 Rounds Only)",
    True,
    "On",
    "Off",
    description="Adds the 5 Rounds Mission of Underdome to the drop list. 20 rounds is not in at all."
)

oidCollectathons = seed_system.BoolSeedOption(
    "Collectathons",
    True,
    "On",
    "Off",
    description="Adds missions like crystal havest, brains, claptrap components. Brains Collection 5 has been lowered to 100 instead of 250."
)

oidSlaughters = seed_system.BoolSeedOption(
    "Circle of Death/Slaughter",
    True,
    "On",
    "Off",
    description="Adds all the base game slaughter missions."
)

oidDuty = seed_system.BoolSeedOption(
    "Circle of Duty",
    True,
    "On",
    "Off",
    description="Adds Circle of Duty missions."
)

oidCraw = seed_system.BoolSeedOption(
    "Crawmerax",
    True,
    "On",
    "Off",
    description="Add Crawmerax mission and enemy to the locations."
)


oidHintType = seed_system.BoolSeedOption(
    "Hint Type",
    False,
    "Spoiler",
    "Vague",
    description="Choose if item hints show item names or just descriptions."
)


seed_options = [oidLootRando, 
                oidUnderdome,
                oidCollectathons,
                oidSlaughters,
                oidDuty,
                oidCraw
            ]
version0 = seed_system.SeedFormat(
    version=0, format_string="xxxxx-xxxxx", seed_options=seed_options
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
            RANDOMIZER_DICT = {}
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

            if self.options[oidUnderdome]:
                load_package('DedicatedDropsRando')
                hellburb = find_object("MissionDefinition", "DedicatedDropsRando.Missions.M_HellBurb")
                gully = find_object("MissionDefinition", "DedicatedDropsRando.Missions.M_Gully")
                angelic = find_object("MissionDefinition", "DedicatedDropsRando.Missions.M_Angelic")
                hellburb.ObjectFlags |= 0x4000
                gully.ObjectFlags |= 0x4000
                angelic.ObjectFlags |= 0x4000
                load_package("dlc2_packagedefinition")
                DLC2_def = find_object("DLCPackageDefinition","dlc2_packagedefinition.DLC2_def")
                DLC2_def.DLCMissions.append(hellburb)
                DLC2_def.DLCMissions.append(gully)
                DLC2_def.DLCMissions.append(angelic)

            fix_claptrap_io()
            add_tracker_missions()
            fix_drop_pools()

            all_locations = []
            for enemy, drops in all_drops.items():
                RANDOMIZER_DICT[enemy] = "Nothing"
                all_locations.append(enemy)

            slaughters_enabled = self.options[oidSlaughters]
            underdome_enabled = self.options[oidUnderdome]
            collectathons_enabled = self.options[oidCollectathons]
            craw_enabled = self.options[oidCraw]
            duty_enabled = self.options[oidDuty]

            seed_missions = []
            for mission in all_missions:
                if not slaughters_enabled and mission.mission_path in CIRCLE_MISSIONS:
                    continue

                if not underdome_enabled and mission.mission_path in UNDERDOME_MISSIONS:
                    continue

                if not collectathons_enabled and mission.collectathon:
                    continue

                if not craw_enabled and mission.mission_path == "dlc3_SideMissions.SideMissions.M_dlc3_UberBoss":
                    continue

                if not duty_enabled and mission.mission_path in DUTY_MISSIONS:
                    continue


                RANDOMIZER_DICT[mission.mission_path] = "Nothing"
                all_locations.append(mission.mission_path)
                seed_missions.append(mission)

            print(f"num items: {len(current_drop_list)}")
            print(f"num locations: {len(all_locations)}")


            while len(current_drop_list):
                picked_item = current_drop_list.pop(self.random.randrange(len(current_drop_list)))
                load_package(picked_item.item_path)
                pool = find_object("Object", picked_item.item_path)
                pool.ObjectFlags |= 0x4000
                
                for item in pool.BalancedItems:
                    item.InvBalanceDefinition.ObjectFlags |= 0x4000


                picked_location = all_locations.pop(self.random.randrange(len(all_locations)))
                #print(f"{picked_location} >>> {picked_item.item_name}")
                RANDOMIZER_DICT[picked_location] = picked_item

            for mission in find_all("MissionDefinition"):
                if not mission.bPlotCritical and mission._path_name() not in RANDOMIZER_DICT.keys():
                    print(f'MissionData("{mission.MissionName}", "{mission._path_name()}", 1),')

            load_package('DedicatedDropsWeapons')
            load_package('DedicatedDropsGear')
            load_package('DedicatedDropsPools')
            load_package('DedicatedDropsRando')
            load_package('gd_itempools_custom')
            load_package('dlc3_gd_CommandDecks')
            dud_object = find_object('ItemPoolDefinition', 'DedicatedDropsRando.Dud.DudPool').BalancedItems[0].InvBalanceDefinition
            for mission in seed_missions:
                current_mission =  find_object("MissionDefinition", mission.mission_path)
                rewards = [None, None, None, None, None]
                if RANDOMIZER_DICT[mission.mission_path] != "Nothing":
                    load_package(RANDOMIZER_DICT[mission.mission_path].item_path)
                    drop = find_object("ItemPoolDefinition", RANDOMIZER_DICT[mission.mission_path].item_path).BalancedItems
                    if not drop:
                        print(RANDOMIZER_DICT[mission.mission_path].item_path)
                    if len(drop) == 4:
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

all_clappy = [
    'Z0_MissionData.MissionObjects.Zone0_ClapTrap_SafeHouse',
    'Z0_MissionData.MissionObjects.Zone0_ClapTrap_Cave',
    'Z1_MissionData.MissionObjects.Zone1_ClapTrap_RepairKit_TrashCave',
]

def fix_claptrap_io():
    for clappy in all_clappy:
        load_package(clappy)
        clappy_def = find_object('InteractiveObjectDefinition', clappy)
        clappy_def.MissionReactions.MissionStatusBehaviorSets = ("Enabled", "Enabled", "Enabled", "Enabled")
        clappy_def.CollisionType = 4
        clappy_def.ObjectFlags |= 0x4000


def add_tracker_missions():
    load_package("DedicatedDropsRando")
    for mission_path in CLAPTRAP_MISSIONS:
        mission = find_object("MissionDefinition", f"DedicatedDropsRando.Missions.ClapTrap.{mission_path.split(".")[-1]}")
        mission.ObjectFlags |= 0x4000


def fix_drop_pools():
    load_package("gd_banditkromboss")
    turret = find_object("WillowVehicle_WheeledVehicle", "gd_banditkromboss.Vehicle.Krom_Turret_Archetype")
    if len(turret.OnDeath1) >= 4 and turret.OnDeath1[3].Class.Name == "Behavior_SpawnItems" and len(turret.OnDeath1[3].ItemPoolList) > 1:
        turret.OnDeath1[3].ItemPoolList = [turret.OnDeath1[3].ItemPoolList[1]]
    turret.ObjectFlags |= 0x4000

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
#make specific package load function
#remove 100% drop coms
#remove omg apc?
#fix tetanus warrens claptrap
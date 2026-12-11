from mods_base import SETTINGS_DIR, BoolOption, ButtonOption
from unrealsdk import load_package, find_object, make_struct,find_all
from .all_drops import all_drops
from .items import all_items
from random import Random, randrange, shuffle
from . import seed_system
from typing import Any
from copy import copy
import os

from .missions import get_all_missions, CIRCLE_MISSIONS, DUTY_MISSIONS, UNDERDOME_MISSIONS, CLAPTRAP_MISSIONS
from .locations import Location, Locations, get_location


oidRandomizer = BoolOption(
    "Randomize Drops",
    False,
    "On",
    "Off"
)

oidLootRando = seed_system.BoolSeedOption(
    "Loot Randomizer",
    True,
    "On",
    "Off",
    description="Include side quests and a few extra drops."
)

oidUnderdome = seed_system.BoolSeedOption(
    "Underdome (5 Rounds Only)",
    True,
    "On",
    "Off",
    description="Adds the 5 Rounds Mission of Underdome to the drop list. Each Arena is it's own mission now. 20 rounds is not in at all."
)

oidCollectathons = seed_system.BoolSeedOption(
    "Collectathons",
    True,
    "On",
    "Off",
    description="Adds missions like crystal havest, brains, claptrap components. Brains Collection 5 has been lowered to 100 instead of 250."
)


oidMobFarms = seed_system.BoolSeedOption(
    "Mob Farms",
    True,
    "On",
    "Off",
    description="Adds mob farms to the enemies locations. Enemies like Defilers, Lance Assassins, Hyperion Soldiers will have drops."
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


oidFreebies = seed_system.BoolSeedOption(
    "Freebies",
    False,
    "On",
    "Off",
    description="Include very simple missions that require little or no work to complete."
)

seed_options = [#oidLootRando, 
                oidUnderdome,
                oidCollectathons,
                oidMobFarms,
                oidSlaughters,
                oidDuty,
                oidCraw,
                oidFreebies
            ]
version0 = seed_system.SeedFormat(
    version=0, format_string="xxxxx-xxxxx", seed_options=seed_options
)


RANDOMIZER_DICT = {}
SEED_LOCATIONS:list[Location] = []
SEED_NUM_ITEMS = 0
class DedicatedDropsSeed(seed_system.Seed):
    seeds_file = SETTINGS_DIR / "DedicatedDropsSDK" / "Dedicated Drops Seeds.txt"
    seed_formats = (version0,)


    random: Random

    def enable(self) -> None:
        self.random = Random(self.data)

        global RANDOMIZER_DICT
        RANDOMIZER_DICT = {}

        #if not self.options[oidLootRando]:
        #    current_drop_list = [item for drops in all_drops.values() for item in drops]
        #    for enemy, drops in all_drops.items():
        #        RANDOMIZER_DICT[enemy] = {}
        #        for item in drops:
        #            picked_item = current_drop_list.pop(self.random.randrange(len(current_drop_list)))
        #            RANDOMIZER_DICT[enemy][item] = picked_item

        #else:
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

        self.random.shuffle(current_drop_list)

        if self.options[oidUnderdome]:
            load_package('DedicatedDropsRando')
            hellburb = find_object("MissionDefinition", "DedicatedDropsRando.Missions.Underdome.M_HellBurb")
            gully = find_object("MissionDefinition", "DedicatedDropsRando.Missions.Underdome.M_Gully")
            angelic = find_object("MissionDefinition", "DedicatedDropsRando.Missions.Underdome.M_Angelic")
            hellburb.ObjectFlags |= 0x4000
            gully.ObjectFlags |= 0x4000
            angelic.ObjectFlags |= 0x4000
            load_package("dlc2_packagedefinition")
            DLC2_def = find_object("DLCPackageDefinition","dlc2_packagedefinition.DLC2_def")
            DLC2_def.DLCMissions.append(hellburb)
            DLC2_def.DLCMissions.append(gully)
            DLC2_def.DLCMissions.append(angelic)
            load_package('dlc2_missions')
            mission = find_object('MissionDefinition', 'dlc2_missions.Missions.M_ClearArenas')
            mission.MissionName = "Underdome Skill Point"
            mission.MissionSummary = "Complete 5 rounds in each coliseum for your skill point. This mission will not repeat."
            mission.ObjectFlags |= 0x4000

        if self.options[oidCollectathons]:
            load_package("dlc1_Missions")
            brains5 = find_object("MissionDefinition", "dlc1_Missions.SideMissions.M_dlc1_TKBrains5")
            brains5.Objectives[0].ObjectiveCount = 100
            brains5.ObjectFlags |= 0x4000


        fix_claptrap_io()
        fix_mission_io()
        add_tracker_missions()
        fix_drop_pools()

        mob_farms_enabled = self.options[oidMobFarms]
        craw_enabled = self.options[oidMobFarms]


        all_locations = []
        from .enemies import Enemy
        for enemy_path, enemy_class in Enemy.registry.items():
            loc_to_print = f'Location("Enemy", "{enemy_path}", "{Enemy.registry[enemy_path].pawn_name}", "Base Game", '
            found_loc = False
            for loc in Locations:
                if enemy_path == loc.path:
                    found_loc = True
                    break

            loc_to_print += f'),'
            #print(loc_to_print)

            if enemy_path == 'dlc3_gd_balance_enemies.CrabWorms.Pawn_Balance_Crawmerax' and not craw_enabled:
                continue

            if not mob_farms_enabled and enemy_class.mob_farm:
                continue

            if enemy_class.underdome_cloned != "":
                #print(f"skipping {enemy_path}")
                continue

            RANDOMIZER_DICT[enemy_path] = "Nothing"
            all_locations.append(enemy_path)


        slaughters_enabled = self.options[oidSlaughters]
        underdome_enabled = self.options[oidUnderdome]
        collectathons_enabled = self.options[oidCollectathons]
        duty_enabled = self.options[oidDuty]
        freebies_enabled = self.options[oidFreebies]

        seed_missions = []
        for mission in get_all_missions():
            found_loc = False
            for loc in Locations:
                if mission.mission_path == loc.path:
                    found_loc = True
                    break
            loc_to_print = f'Location("Mission", "{mission.mission_path}", "{mission.mission_name}", "Base Game", '
                
            loc_to_print += f'),'
            #print(loc_to_print)

            if not freebies_enabled and mission.freebie:
                continue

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

        global SEED_LOCATIONS, SEED_NUM_ITEMS
        SEED_NUM_ITEMS = len(current_drop_list)
        SEED_LOCATIONS = [location for location in all_locations]

        self.random.shuffle(all_locations)

        while len(current_drop_list):
            if not len(all_locations):
                break

            picked_item = current_drop_list.pop(self.random.randrange(len(current_drop_list)))
            load_package(picked_item.item_path)
            pool = find_object("Object", picked_item.item_path)
            pool.ObjectFlags |= 0x4000
            
            for item in pool.BalancedItems:
                item.InvBalanceDefinition.ObjectFlags |= 0x4000


            picked_location = all_locations.pop(self.random.randrange(len(all_locations)))
            RANDOMIZER_DICT[picked_location] = picked_item
            

        #for mission in find_all("MissionDefinition"):
        #    if not mission.bPlotCritical and mission._path_name() not in RANDOMIZER_DICT.keys():
        #        print(f'MissionData("{mission.MissionName}", "{mission._path_name()}", 1),')

        load_package('DedicatedDropsWeapons')
        load_package('DedicatedDropsGear')
        load_package('DedicatedDropsPools')
        load_package('DedicatedDropsRando')
        dud_object = find_object('ItemPoolDefinition', 'DedicatedDropsRando.Dud.DudPool').BalancedItems[0].InvBalanceDefinition
        presentation = find_object("InventoryCardPresentationDefinition", "gd_InventoryPresentations.Definitions.MissionObject")
        for mission in seed_missions:
            current_mission =  find_object("MissionDefinition", mission.mission_path)
            current_mission.RewardIconPresentationDefinition = presentation
            rewards = [None, None, None, None, None]
            if RANDOMIZER_DICT[mission.mission_path] != "Nothing":
                load_package(RANDOMIZER_DICT[mission.mission_path].item_path)
                drop = find_object("ItemPoolDefinition", RANDOMIZER_DICT[mission.mission_path].item_path).BalancedItems
                #if not drop:
                #    print(RANDOMIZER_DICT[mission.mission_path].item_path)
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

        generate_tracker(self)


            

all_clappy = [
    'Z0_MissionData.MissionObjects.Zone0_ClapTrap_SafeHouse',
    'Z0_MissionData.MissionObjects.Zone0_ClapTrap_Cave',
    'Z1_MissionData.MissionObjects.Zone1_ClapTrap_NewHaven',
    'Z1_MissionData.MissionObjects.Zone1_ClapTrap_TrashCave',
    'Z1_MissionData.MissionObjects.Zone1_ClapTrap_Scrapyard',
    'Z1_MissionData.MissionObjects.Zone1_ClapTrap_Canyon',
    'Z1_MissionData.MissionObjects.Zone1_ClapTrap_TrashCoast',
    'Z2_MissionData.MissionObjects.Zone2_ClapTrap_Sanctuary',
    'dlc1_missiondata.MissionObjects.dlc1_MO_ClapTrap_Mill',
    'dlc3_SideMissionData.MissionObjects.MO_dlc3_ClapTrap_01',
]

def fix_claptrap_io():
    for clappy in all_clappy:
        load_package(clappy)
        clappy_def = find_object('InteractiveObjectDefinition', clappy)
        clappy_def.MissionReactions.MissionStatusBehaviorSets = ("Enabled", "Enabled", "Enabled", "Enabled")
        clappy_def.CollisionType = 4
        clappy_def.ObjectFlags |= 0x4000

    tenanus_repairkit = find_object("InteractiveObjectDefinition", "Z1_MissionData.MissionObjects.Zone1_ClapTrap_RepairKit_TrashCave")
    tenanus_repairkit.MissionReactions.MissionStatusBehaviorSets = ("Off", "Activated", "Used", "Used")
    tenanus_repairkit.ObjectFlags |= 0x4000


def fix_mission_io():
    load_package("Z1_MissionData")
    bandit_treasure = find_object('InteractiveObjectDefinition', "Z1_MissionData.MissionObjects.Zone1_BanditJournal")
    bandit_treasure.MissionReactions.MissionStatusBehaviorSets = ("Enabled", "Disabled", "Disabled", "Enabled")
    bandit_treasure.ObjectFlags |= 0x4000

    treasure_map = find_object('InteractiveObjectDefinition', "Z1_MissionData.MissionObjects.Zone1_BanditTreasureMap")
    treasure_map.MissionReactions.MissionStatusBehaviorSets = ("Off", "Off", "On", "On")
    treasure_map.ObjectFlags |= 0x4000

    load_package("dlc1_missiondata")
    tks_leg = find_object('InteractiveObjectDefinition', "dlc1_missiondata.MissionObjects.MD_dlc1_TKsLeg")
    tks_leg.MissionReactions.MissionStatusBehaviorSets = ("Enabled", "Disabled", "Disabled", "Enabled")
    tks_leg.ObjectFlags |= 0x4000


def add_tracker_missions():
    load_package("DedicatedDropsRando")
    for mission_path in CLAPTRAP_MISSIONS:
        mission = find_object("MissionDefinition", f"DedicatedDropsRando.Missions.ClapTrap.{mission_path.split('.')[-1]}")
        mission.ObjectFlags |= 0x4000


def zero_out_drop(pawn_path:str, pool_path:str):
    ai_def = find_object("AIPawnBalanceDefinition", pawn_path)
    for item in ai_def.DefaultItemPoolList:
        if item.ItemPool._path_name() == pool_path:
            item.PoolProbability.BaseValueConstant = 0
            item.PoolProbability.BaseValueAttribute = None
            item.PoolProbability.InitializationDefinition = None
            item.PoolProbability.BaseValueScaleConstant = 0
            break
    return ai_def


def fix_drop_pools():
    load_package("gd_banditkromboss")
    turret = find_object("WillowVehicle_WheeledVehicle", "gd_banditkromboss.Vehicle.Krom_Turret_Archetype")
    if len(turret.OnDeath1) >= 4 and turret.OnDeath1[3].Class.Name == "Behavior_SpawnItems" and len(turret.OnDeath1[3].ItemPoolList) > 1:
        turret.OnDeath1[3].ItemPoolList = [turret.OnDeath1[3].ItemPoolList[1]]
    turret.ObjectFlags |= 0x4000

    load_package("gd_Balance_Enemies_Creatures")
    rakkinishu = zero_out_drop("gd_Balance_Enemies_Creatures.Rakk.Pawn_Balance_Rakk_Rakkinishu", 'gd_itempools.BOSSPools.Pool_Rakkinishu_Shield')
    rakkinishu.ObjectFlags |= 0x4000

    load_package("gd_Balance_Enemies_Humans")
    weewee = zero_out_drop("gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_KingWeeWee", 'gd_itempools.CustomPools.KingWeeWee_Shield')
    weewee.ObjectFlags |= 0x4000

    load_package("dlc3_gd_balance_enemies")
    CLAssassinNamed1 = zero_out_drop("dlc3_gd_balance_enemies.CrimsonLance.Named.Pawn_Balance_CLAssassinNamed1", 'dlc3_gd_itempools.ClassMods.dlc3_Pool_UniqueClassMod_Specter')
    CLAssassinNamed2 = zero_out_drop("dlc3_gd_balance_enemies.CrimsonLance.Named.Pawn_Balance_CLAssassinNamed2", 'dlc3_gd_itempools.ClassMods.dlc3_Pool_UniqueClassMod_Specter')
    CLAssassinNamed3 = zero_out_drop("dlc3_gd_balance_enemies.CrimsonLance.Named.Pawn_Balance_CLAssassinNamed3", 'dlc3_gd_itempools.ClassMods.dlc3_Pool_UniqueClassMod_Specter')
    CLAssassinNamed4 = zero_out_drop("dlc3_gd_balance_enemies.CrimsonLance.Named.Pawn_Balance_CLAssassinNamed4", 'dlc3_gd_itempools.ClassMods.dlc3_Pool_UniqueClassMod_Specter')
    CLAssassinNamed5 = zero_out_drop("dlc3_gd_balance_enemies.CrimsonLance.Named.Pawn_Balance_CLAssassinNamed5", 'dlc3_gd_itempools.ClassMods.dlc3_Pool_UniqueClassMod_Specter')
    CLAssassinNamed1.ObjectFlags |= 0x4000
    CLAssassinNamed2.ObjectFlags |= 0x4000
    CLAssassinNamed3.ObjectFlags |= 0x4000
    CLAssassinNamed4.ObjectFlags |= 0x4000
    CLAssassinNamed5.ObjectFlags |= 0x4000

    devastator = zero_out_drop("dlc3_gd_balance_enemies.CrimsonLance.Pawn_Balance_Devastator", 'dlc3_gd_itempools.ClassMods.dlc3_Pool_UniqueClassMod_Ogre')
    devastator.ObjectFlags |= 0x4000

    badass_devastator = zero_out_drop("dlc3_gd_balance_enemies.CrimsonLance.Pawn_Balance_BadassDevastator", 'dlc3_gd_itempools.ClassMods.dlc3_Pool_UniqueClassMod_Marine')
    badass_devastator.ObjectFlags |= 0x4000


def get_randomizer_value() -> bool:
    return oidRandomizer.value

def get_current_seed():
    return DedicatedDropsSeed.current_seed

def get_loot_rando():
    return oidRandomizer.value

def get_new_drop(enemy_balance,dropped_item) -> str:
    return RANDOMIZER_DICT[enemy_balance][dropped_item]

def get_randomizer_dict():
    return RANDOMIZER_DICT


#TODO
#remove vanilla drops/ wee wee/spectre
#swap claptrap missions

def generate_tracker(self:seed_system.Seed) -> str:
    seeds_file = SETTINGS_DIR / "DedicatedDropsSDK"
    if not os.path.exists(seeds_file):
        os.makedirs(SETTINGS_DIR / "DedicatedDropsSDK")
    path = os.path.join(seeds_file, f"{self.string}.txt")
    if os.path.exists(path):
        return path


    with open(path, "w", encoding="utf-8") as file:
        item_warning = (
            " (not all accessible)"
            if SEED_NUM_ITEMS > len(SEED_LOCATIONS)
            else ""
        )

        file.write(
            f"Loot Randomizer Seed {self.string}\n\n"
            f"Total locations: {len(SEED_LOCATIONS)}\n"
            f"Total items: {SEED_NUM_ITEMS}{item_warning}\n\n"
        )
        for option in seed_options:
            file.write(
                f"{option.identifier}: {'On' if self.options[option] else 'Off'}\n"
            )


        all_locations = [location for location in Locations if location.path in RANDOMIZER_DICT.keys()]

        current_title = "Base Game"
        file.write(f"\n{current_title}\n")
        for location in all_locations:
            if current_title != location.content_title:
                current_title = location.content_title
                file.write(f"\n{current_title}\n")

            file.write(f"{location.type}: {location.name}\n")

    return path

def update_tracker(location: Location, drop: bool) -> None:
    #if not is_client():
    #    options.mod_instance.SendTracker(str(location), drop)


    from .enemies import oidHintType
    log_item = drop or oidHintType.value
    

    none_log = f"{location.type}: {location.name}\n"
    
    if RANDOMIZER_DICT[location.path] == "Nothing":
        hint_log = f"{location.type}: {location.name} - Nothing\n"
        full_log = f"{location.type}: {location.name} - Nothing\n"
    else:
        hint_log = f"{location.type}: {location.name} - {RANDOMIZER_DICT[location.path].hint_prefix} {RANDOMIZER_DICT[location.path].hint_suffix}\n"
        full_log = f"{location.type}: {location.name} - {RANDOMIZER_DICT[location.path].item_name}\n"

    path = generate_tracker(DedicatedDropsSeed.current_seed)

    try:
        with open(path, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except:
        with open(path, "r") as file:
            lines = file.readlines()

    for index in range(len(lines)):
        line = lines[index]

        if line == none_log:
            lines[index] = full_log if log_item else hint_log
            with open(path, "w", encoding="utf-8") as file:
                file.writelines(lines)
            return

        if line == hint_log:
            if log_item:
                lines[index] = full_log
                with open(path, "w", encoding="utf-8") as file:
                    file.writelines(lines)
            return

        if line == full_log:
            return

def populate_tracker(spoiler: bool) -> None:
    path = generate_tracker(DedicatedDropsSeed.current_seed)

    with open(path, "r", encoding="utf-8") as file:
        lines = file.readlines()

    for location_path in SEED_LOCATIONS:
        location = get_location(location_path)
        none_log = f"{location.type}: {location.name}\n"
        
        if RANDOMIZER_DICT[location.path] == "Nothing":
            hint_log = f"{location.type}: {location.name} - Nothing\n"
            full_log = f"{location.type}: {location.name} - Nothing\n"
        else:
            hint_log = f"{location.type}: {location.name} - {RANDOMIZER_DICT[location.path].hint_prefix} {RANDOMIZER_DICT[location.path].hint_suffix}\n"
            full_log = f"{location.type}: {location.name} - {RANDOMIZER_DICT[location.path].item_name}\n"

        for index in range(len(lines)):
            line = lines[index]

            if line == full_log:
                break

            if line in (none_log, hint_log):
                lines[index] = full_log if spoiler else hint_log
                break

    with open(path, "w", encoding="utf-8") as file:
        file.writelines(lines)

def populate_hints() -> None:
    populate_tracker(False)

def populate_spoilers() -> None:
    populate_tracker(True)

def seed_tracker_clicked() -> None:
    if not DedicatedDropsSeed.current_seed:
        return
    os.startfile(generate_tracker(DedicatedDropsSeed.current_seed))



"""
Disable sidequest XP
toggle_sidequest_xp command 

toggle_combat_xp command

T.K. Brains 5 lowered to 100 brains

Underdome quest split into 3 (still get a skill point for finishing all 3)

Underdome quests drop thier item after round 3 where loot normally spawns

Added an "Always On Level" option which will make the game scale with you

To start a loot randomizer run, go to "Loot Rando Options" at the bottom of Dedicated Drops Options
Turn "Randomize Drops" ON
Click "Seed Options"
Click "New Seed"
Choose your seed options
Click "GENERATE SEED" and wait, the game will freeze for a second
A pop up will show when its finished randomizing and youre set

Trackers are in sdk_mods/settings/DedicatedDropsSDK

Known Issues:
Claptrap repair missions might be accepted from their original broken location
Some claptrap repair missions give backpack sdus every time
Some enemies with rare vanilla drops may still drop, for example the leviathan from rakk hive
"""
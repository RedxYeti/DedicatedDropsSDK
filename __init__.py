from typing import Any 
import os

from mods_base import hook, build_mod, keybind, get_pc, BoolOption, ButtonOption, MODS_DIR, NestedOption, ENGINE, command
from unrealsdk import find_object, find_class, find_all, load_package, make_struct
from unrealsdk.hooks import Type, Block, add_hook, prevent_hooking_direct_calls
from unrealsdk.unreal import BoundFunction, UObject, WrappedStruct,notify_changes

from ui_utils import OptionBox, OptionBoxButton

from .maps import Map, get_mission_status
from .enemies import Enemy, oidALSlider, oidHintType, do_underdome_drop
from .randomizer import DedicatedDropsSeed, get_randomizer_value, oidRandomizer, get_randomizer_dict, get_loot_rando, update_tracker, populate_hints, populate_spoilers,seed_tracker_clicked
from .missions import get_num_drops, CLAPTRAP_MISSIONS
from .locations import get_location
from .echos import echo_dict


@hook("WillowGame.WillowGameInfo:PreCommitMapChange", Type.POST)
def FinalizedMapChange(obj:UObject, args:WrappedStruct, ret:Any, func:BoundFunction) -> Any:
    set_xp_gain(oidBlockXPGain.value)
    map_name = args.NextMapName
    #print(map_name)
    map_class = Map.registry.get(map_name)
    if map_class:
        map_class().on_map_loaded()
        
    global reload_bind_hit
    if reload_bind_hit:
        reload_bind_hit = False
        if map_name in dlc4_maps.keys():
            kismet = find_object('SeqVar_Int', f'{dlc4_maps[map_name][0]}')
            kismet.bLinkToAttribute = False
            kismet.IntValue = dlc4_maps[map_name][1]
        else:
            if get_pc().GetCachedProfile().LastVisitedTeleporter == midway_points[map_name]["travel_name"]:
                teleporter = find_object('TeleporterDestination',midway_points[map_name]["teleporter"])
                teleporter.ExitPoints = [find_object('Note', note) for note in midway_points[map_name]["notes"]]

    if oidAlwaysOnLevel.value:
        level = get_pc().Pawn.GetExpLevel()
        for game_balance in find_all("GameBalanceDefinition"):
            for region in game_balance.BalanceByRegion:
                region.DefaultGameStage.BaseValueConstant = level
                region.DefaultGameStage.BaseValueAttribute = None
                region.DefaultGameStage.InitializationDefinition = None
                region.DefaultGameStage.BaseValueScaleConstant = 1
                for mission in region.MissionOverrides:
                    mission.Gamestage.BaseValueConstant = level
                    mission.Gamestage.BaseValueAttribute = None
                    mission.Gamestage.InitializationDefinition = None
                    mission.Gamestage.BaseValueScaleConstant = 1

            
@hook("WillowGame.WillowGameInfo:PostCommitMapChange", Type.POST)
def DD_PostCommitMapChange(obj:UObject, args:WrappedStruct, ret:Any, func:BoundFunction) -> Any:
    map_name = ENGINE.GetCurrentWorldInfo().GetMapName()
    map_class = Map.registry.get(map_name)
    if map_class:
        map_class().on_map_loaded_post()
        

@hook("WillowGame.WillowVehicle:Died", Type.PRE)
def AnyVehicleDied(obj: UObject, args: WrappedStruct, ret: Any, func: BoundFunction) -> None:
    if not obj.ObjectArchetype:
        return
    
    enemy_balance = obj.ObjectArchetype._path_name()
    #print(enemy_balance)
    enemy_class = Enemy.registry.get(enemy_balance)
    if enemy_class:
        enemy_inst = enemy_class()
        enemy_inst.pawn = obj
        enemy_inst.on_enemy_death()


@hook("WillowGame.WillowPawn:Died", Type.PRE)
def AnyPawnDied(obj: UObject, args: WrappedStruct, ret: Any, func: BoundFunction) -> None:
    if not obj.BalanceDefinitionState or not obj.BalanceDefinitionState.BalanceDefinition:
        return
    enemy_balance = obj.BalanceDefinitionState.BalanceDefinition._path_name()
    #print(enemy_balance)
    enemy_class = Enemy.registry.get(enemy_balance)
    if enemy_class:
        enemy_inst = enemy_class()
        enemy_inst.pawn = obj
        enemy_inst.on_enemy_death()



@hook("WillowGame.WillowPlayerController:openl", Type.PRE)
def LoadGameCheck(obj: UObject, args: WrappedStruct, ret: Any, func: BoundFunction) -> Any:
    if not oidOasis.value and args.openurl == 'Scrap_Oasis_P?listen':
        func('Arid_Arena_Coliseum_P?listen')
        return Block

    
item_pool_default = find_class('ItemPool').ClassDefaultObject
def spawn_mission_reward(inv_bal:UObject, game_stage:int, pc:UObject, awesome_level:int) -> UObject:
    _, new_items = item_pool_default.SpawnBalancedInventoryFromInventoryBalanceDefinition(
                    inv_bal, 1, game_stage, int(awesome_level), pc, []
                    )
    return new_items[0]


@hook("WillowGame.QuestAcceptGFxMovie:extChoiceConfirmed", Type.PRE)
def DD_extChoiceConfirmed(obj: UObject, args: WrappedStruct, ret: Any, func: BoundFunction) -> Any:
    if get_randomizer_value() and get_loot_rando():
        mission_element = obj.MissionList[obj.SelectedMissionNumber]
        mission = mission_element.MissionDef
        if mission_element.Status == 0 and get_mission_status(mission._path_name()) == 4:
            for PRIInfo in ENGINE.GetCurrentWorldInfo().GRI.PRIArray:
                pc = PRIInfo.Owner
                pt = pc.GetCurrentPlaythrough()
                has_mission, index = pc.PlayerHasMission(mission)
                if has_mission:
                    for i in range(len(mission.Objectives)):
                        objective = make_struct("MissionObjectiveStatus", StatId=mission.Objectives[i].StatId, CurrentAmount=0)
                        pc.MissionPlaythroughData[pt].MissionList[index].Objectives.append(objective)

                    pc.SetMissionStatus(index, 1)
                    pc.SetActiveMission(mission)
                    
                    if pc.WorldInfo.NetMode != 3:
                        mission_tracker = pc.WorldInfo.Game.MissionTracker
                        mission_tracker.RemoveMission(mission)
                        mission_tracker.AddMission(mission)
                        mission_tracker.NotifyMissionObservers(mission, 1)



@hook("WillowGame.WillowPlayerController:GetMissionEligibility", Type.PRE)
def DD_GetMissionEligibility(obj: UObject, args: WrappedStruct, ret: Any, func: BoundFunction) -> Any:
    if get_randomizer_value() and get_loot_rando():
        with prevent_hooking_direct_calls():
            if func(args) == 0:
                return

            mission = args.InMission
            if not mission:
                return
            mission_path = mission._path_name()
            if mission_path in get_randomizer_dict().keys() and get_mission_status(mission_path) == 4:
                return Block, 0



@hook("WillowGame.WillowPlayerController:ServerCertificateClosed", Type.PRE)
def DD_ServerCertificateClosed(obj:UObject, args:WrappedStruct, ret:Any, func:BoundFunction) -> Any:
    mission = find_object('MissionDefinition', 'dlc2_missions.Missions.M_ClearArenas')
    world_info = get_pc().WorldInfo
    map_name = world_info.GetMapName()

    match map_name:
        case "dlc2_hellburb_p":
            objective_index = 0

        case "dlc2_ruins_p":
            objective_index = 1

        case "dlc2_Gully_P":
            objective_index = 2

    for PRIInfo in ENGINE.GetCurrentWorldInfo().GRI.PRIArray:
        pc = PRIInfo.Owner
        has_mission, _ = pc.PlayerHasMission(mission)
        if not has_mission:
            pc.ClientAddMission(mission)

    world_info.Game.MissionTracker.UpdateObjective(mission, objective_index)


@hook("WillowGame.WillowGFxColiseumOverlayMovie:ShowResultsScreen", Type.PRE)
def DD_ClientColiseumNotify(obj:UObject, args:WrappedStruct, ret:Any, func:BoundFunction) -> Any:
    if get_randomizer_value() and get_loot_rando():
        if obj.CachedRound == 3:
            current_map = get_pc().WorldInfo.GetMapName()
            do_underdome_drop(current_map)


@hook("WillowGame.MissionDefinition:GetExperienceReward", Type.PRE)
def DD_GetExperienceReward(obj: UObject, args: WrappedStruct, ret: Any, func: BoundFunction) -> Any: 
    if oidDisableSideQuestXP.value and obj._path_name() in get_randomizer_dict().keys():
        return Block, 0



@command("toggle_sidequest_xp")
def toggle_sidequest_xp(*_):
    oidDisableSideQuestXP.value = not oidDisableSideQuestXP.value
    message = "Disabled" if oidDisableSideQuestXP.value else "Enabled"
    print(f"[DedicatedDropsSDK] Sidequest XP {message}")
    dedicated_drops.save_settings()




@hook("WillowGame.MissionDefinition:GetAwesomeLevel", Type.PRE)
def DD_GetAwesomeLevel(obj: UObject, args: WrappedStruct, ret: Any, func: BoundFunction) -> Any:
    if get_randomizer_value() and get_loot_rando() and obj._path_name() in get_randomizer_dict().keys():
        with prevent_hooking_direct_calls():
            return Block, int(get_pc().Pawn.GetExpLevel() * oidALSlider.value)

@hook("WillowGame.MissionTracker:GrantMissionRewards", Type.POST)
def DD_GrantMissionRewards(obj: UObject, args: WrappedStruct, ret: Any, func: BoundFunction) -> Any:
    if get_randomizer_value() and get_loot_rando():
        mission = args.InMission
        mission_path = mission._path_name()
        randomizer_dict = get_randomizer_dict()
        if mission._path_name() in randomizer_dict.keys():
            update_tracker(get_location(mission_path), True)

            for PRIInfo in ENGINE.GetCurrentWorldInfo().GRI.PRIArray:
                pc = PRIInfo.Owner
                if mission_path in CLAPTRAP_MISSIONS:
                    tracking_mission_name = f"DedicatedDropsRando.Missions.ClapTrap.{mission.Name}"
                    if get_mission_status(tracking_mission_name) != 4:
                        tracking_mission = find_object("MissionDefinition", tracking_mission_name)
                        pc.ClientAddMission(tracking_mission)
                        has_mission, index = pc.PlayerHasMission(tracking_mission)
                        if has_mission:
                            pc.SetMissionStatus(index, 2)
                            pc.ConditionalGrantRewardsAndCompleteMission(tracking_mission, pc.PlayerReplicationInfo)

                if not PRIInfo.Owner.GetInventoryPawn():
                    continue
                pawn = pc.GetInventoryPawn()

                if randomizer_dict[mission_path] == "Nothing":
                    continue

                num_drops = get_num_drops(mission_path) - 1
                if num_drops > 0:
                    game_stage = mission.GetGameStage()
                    awesome_level = mission.GetAwesomeLevel() * oidALSlider.value
                    if randomizer_dict[mission_path].hint_suffix == "Class Mod":
                        item_reward = mission.GetItemRewardForPlayer(pc)
                    else:
                        item_reward = mission.ItemRewards[0]

                    for i in range(num_drops):
                        inv = spawn_mission_reward(item_reward, game_stage, pc, awesome_level)
                        inv.GiveTo(pawn, False)
                        pc.CloneMissionReward(inv) 
    

@hook("Engine.Inventory:GiveTo", Type.PRE)
def DD_GiveTo(obj: UObject, args: WrappedStruct, ret: Any, func: BoundFunction) -> Any:
    if args.Other.Class.Name != "WillowPlayerPawn":
        return
    
    def_data = obj.DefinitionData
    if not hasattr(def_data, "ItemDefinition"):
        return

    presentation = def_data.ItemDefinition.Presentation
    if presentation and presentation.Name == "DudPresentation":
        return Block


@hook("WillowGame.WillowPlayerController:PickupSomething", Type.PRE)
def DD_PickupSomething(obj: UObject, args: WrappedStruct, ret: Any, func: BoundFunction) -> Any:
    current_pickup = obj.GetCurrentPickupable()
    if not current_pickup:
        return
    
    def_data = current_pickup.Inventory.DefinitionData
    if not hasattr(def_data, "ItemDefinition"):
        return

    presentation = def_data.ItemDefinition.Presentation
    if presentation and presentation.Name == "DudPresentation":
        obj.ClientSpawnPickupableMesh(current_pickup)
        current_pickup.Behavior_Destroy()
        return Block


reload_bind_hit = False
dlc4_maps = {
    'DLC4_Arid_Badlands_p': ['DLC4_Arid_Badlands_p.TheWorld:PersistentLevel.Main_Sequence.SeqVar_Int_1', 60],
    'DLC4_Wayward_Pass_p': ['DLC4_Wayward_Pass_p.TheWorld:PersistentLevel.Main_Sequence.SeqVar_Int_25', 6],
}
midway_points = {
    'dlc1_swamp_ned_p': {"travel_name": "HallowsEndTownEntranceSave",
                         "teleporter": 'dlc1_swamp_ned_p.TheWorld:PersistentLevel.TeleporterDestination_1',
                         "notes": [
                             'dlc1_swamp_ned_p.TheWorld:PersistentLevel.Note_12',
                             'dlc1_swamp_ned_p.TheWorld:PersistentLevel.Note_13',
                             'dlc1_swamp_ned_p.TheWorld:PersistentLevel.Note_14',
                             'dlc1_swamp_ned_p.TheWorld:PersistentLevel.Note_15',
                         ]},

    'dlc1_mill_p': {"travel_name": "LumberYardBridgeEntranceSave",
                    "teleporter": 'dlc1_mill_p.TheWorld:PersistentLevel.TeleporterDestination_0',
                    "notes": [
                        'dlc1_mill_p.TheWorld:PersistentLevel.Note_24',
                        'dlc1_mill_p.TheWorld:PersistentLevel.Note_25',
                        'dlc1_mill_p.TheWorld:PersistentLevel.Note_26',
                        'dlc1_mill_p.TheWorld:PersistentLevel.Note_27',
                    ]},

    'dlc3_NLanceStrip_p': {"travel_name": "RidgewayMidpointEntranceSave",
                           "teleporter": 'dlc3_NLanceStrip_p.TheWorld:PersistentLevel.TeleporterDestination_1',
                           "notes": [
                               'dlc3_NLanceStrip_p.TheWorld:PersistentLevel.Note_40',
                               'dlc3_NLanceStrip_p.TheWorld:PersistentLevel.Note_41',
                               'dlc3_NLanceStrip_p.TheWorld:PersistentLevel.Note_42',
                               'dlc3_NLanceStrip_p.TheWorld:PersistentLevel.Note_43',
                           ]},

    'DLC4_Tartarus_Station_p': {"travel_name": "tartarusstationtown",
                                "teleporter": "DLC4_Tartarus_Station_p.TheWorld:PersistentLevel.TeleporterDestination_2",
                                "notes": [
                                    'DLC4_Tartarus_Station_p.TheWorld:PersistentLevel.Note_32',
                                    'DLC4_Tartarus_Station_p.TheWorld:PersistentLevel.Note_33',
                                    'DLC4_Tartarus_Station_p.TheWorld:PersistentLevel.Note_34',
                                    'DLC4_Tartarus_Station_p.TheWorld:PersistentLevel.Note_35',
                                ]},

}
@keybind("Reload Map",description="Saves the game, then fully reloads the current map you're in.")
def reload_map():
    pc = get_pc()
    keybind_map = pc.WorldInfo.GetMapName()
    global reload_bind_hit
    if keybind_map in dlc4_maps.keys():
        reload_bind_hit = True

    if keybind_map in midway_points.keys():
        for key, item in midway_points.items():
            if item["travel_name"] == pc.GetCachedProfile().LastVisitedTeleporter:
                reload_bind_hit = True
                
    pc.sg_save_game()
    current_map = pc.WorldInfo.GetMapName()
    pc.openl(current_map)



ExperienceResourcePool = find_class("ExperienceResourcePool").ClassDefaultObject
def xp_gain_toggled(option, new_value):
    set_xp_gain(new_value)
    message = "Disabled" if new_value else "Enabled"
    print(f"[DedicatedDropsSDK] Combat XP {message}")


@command("toggle_combat_xp")
def toggle_combat_xp(*_):
    value = not bool(ExperienceResourcePool.ExpAllPointsScale)
    value = not value
    set_xp_gain(value)


def set_xp_gain(new_value):
    xp_gain = 0 if new_value else 1
    get_pc().ConsoleCommand(f"set ExperienceResourcePool ExpAllPointsScale {xp_gain}")

    try:
        oidBlockXPGain.value = new_value
        dedicated_drops.save_settings()
    except:
        pass


def open_drop_chances(option):
    stripped_dir = str(MODS_DIR).strip("sdk_mods")
    full_path = f"{stripped_dir}\\WillowGame\\CookedPC\\DLC\\DedicatedDropsSDK\\BL1 Dedicated Drops Chances.txt"
    if os.path.exists(full_path):
        os.startfile(full_path)


oidEchoLogs = BoolOption(
    "Replay Echo Logs",
    True,
    "On",
    "Off",
    description="Replay Echo Logs on repeated missions."
)

@hook("Engine.Actor:UsedBy", Type.PRE)
def DD_UsedBy(obj: UObject, args: WrappedStruct, ret: Any, func: BoundFunction) -> Any:
    if get_randomizer_value() and get_loot_rando():
        used_obj = obj._path_name()
        if used_obj in echo_dict.keys():
            echo = find_object("EchoCallDefinition", echo_dict[used_obj])
            call_list = obj.WorldInfo.Game.EchoTracker.EchoCallList
            if echo in call_list:
                call_list.remove(echo)




oidAlwaysOnLevel = BoolOption(
    "Always On Level",
    False,
    "On",
    "Off",
    description="Force Enemies and Missions to be always on level with you."
)

oidDropChances = ButtonOption(
    "Open Drops",
    on_press=open_drop_chances
)


oidBlockXPGain = BoolOption(
    "Block XP Gain",
    False,
    "On",
    "Off",
    description=f"Stops XP Gain for farming.",
    on_change=xp_gain_toggled
)

oidOasis = BoolOption(
    "Oasis Installed",
    False,
    "On",
    "Off",
    description=f"Turn this on if you have oasis installed.",
)

oidDisableSideQuestXP = BoolOption(
    "Disable Sidequest XP",
    False,
    "On",
    "Off",
    description="Disables Repeatable Sidequest XP for Loot Rando."
)


def fill_spoilers(option, button):
    if option.title == "Fill in Spoilers" and button.name == "Fill in Spoilers":
        populate_spoilers()
    elif option.title == "Fill in Hints" and button.name == "Fill in Hints":
        populate_hints()


def show_box(option):
    if option.identifier == "Fill in Spoilers":
        oidSpoilerFillBox.show()
    else:
        oidHintFillBox.show()


oidSpoilerFillBox = OptionBox(
    title="Fill in Spoilers",
    message="Warning: You are about to fill in your tracker with the item name for every drop.\nContinue?",
    buttons=[OptionBoxButton("Fill in Spoilers"), OptionBoxButton("Cancel")],
    on_select=fill_spoilers
)

oidHintFillBox = OptionBox(
    title="Fill in Hints",
    message="Warning: You are about to fill in your tracker with the hint for every drop.\nContinue?",
    buttons=[OptionBoxButton("Fill in Hints"), OptionBoxButton("Cancel")],
    on_select=fill_spoilers
)

oidSpoilerButton = ButtonOption(
    "Fill in Spoilers",
    on_press=show_box,
    description="Fill in all the Items Names."
)

oidHintButton = ButtonOption(
    "Fill in Hints",
    on_press=show_box,
    description="Fill in all the Items Hints."
)

def open_tracker(*_):
    seed_tracker_clicked()


oidTrackerOption = ButtonOption(
    "Open Seed Tracker",
    on_press=open_tracker,
    description="Open the current seed's tracker."
)


oidSpoilerNest = NestedOption(
    "Current Tracker Options",
    [oidTrackerOption, oidHintButton, oidSpoilerButton]
)

main_seed_options = NestedOption(
    "Seed Options",
    children=[
            DedicatedDropsSeed.new_seed_menu(),
            DedicatedDropsSeed.edit_seeds_button(),
            DedicatedDropsSeed.select_seed_menu()
    ]
)

seed_options = [oidRandomizer,
                oidHintType,
                oidDisableSideQuestXP,
                #oidEchoLogs,
                oidSpoilerNest,
                main_seed_options,
]

oidRandomizerNest = NestedOption(
    "Loot Rando Options",
    children=seed_options,
)
main_options = [oidDropChances, oidALSlider, oidBlockXPGain, oidAlwaysOnLevel, oidOasis, oidRandomizerNest]

def mod_enabled():

    DedicatedDropsSeed.enable_seed()

    for manufacturer in find_all("ManufacturerDefinition"):
        if len(manufacturer.Grades) == 6:
            grades = [grade for grade in manufacturer.Grades]
            for grade in grades:
                manufacturer.Grades.append(grade)

    load_package("DedicatedDropsRando")
    for mission in CLAPTRAP_MISSIONS:
        mission_name = mission.split(".")[-1]
        tracking_mission = find_object("MissionDefinition", f"DedicatedDropsRando.Missions.ClapTrap.{mission_name}")
        tracking_mission.ObjectFlags |= 0x4000


    


dedicated_drops = build_mod(options=main_options,
           on_enable=mod_enabled,
           on_disable=DedicatedDropsSeed.disable_seed)


def ValidateDefinition(*_):
    #forced sanity saver for people who disable the mod
    return Block, True
add_hook("WillowGame.WillowPlayerController:ValidateItemDefinition", Type.PRE, "ValidateItemDefinition", ValidateDefinition)
add_hook("WillowGame.WillowPlayerController:ValidateWeaponDefinition", Type.PRE, "ValidateWeaponDefinition", ValidateDefinition)
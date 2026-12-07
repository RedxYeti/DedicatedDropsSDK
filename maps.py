from mods_base import get_pc
from unrealsdk import find_object, make_struct, load_package
from unrealsdk.unreal import UObject, WrappedStruct

from .randomizer import get_randomizer_value, get_loot_rando

def get_mission_status(mission_name:str) -> int:
    pc = get_pc()
    PlayThroughNumber = pc.GetCurrentPlaythrough()
    in_mission = find_object("MissionDefinition", mission_name)
    for mission in pc.MissionPlaythroughData[PlayThroughNumber].MissionList:
        if mission.MissionDef == in_mission:
            return mission.Status
    return 0

def make_new_link(link_op:UObject, index:int = 0) -> WrappedStruct:
    return make_struct("SeqOpOutputInputLink",
                        LinkedOp=link_op,
                        InputLinkIdx=index)

class Map:
    registry = {}

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        Map.registry[cls.name] = cls#type:ignore

    def on_map_loaded(self):
        pass

    def on_map_loaded_post(self):
        pass


class AridBadlands(Map):
    name = "arid_p"

    def on_map_loaded(self):
        if get_randomizer_value() and get_loot_rando():
            if get_mission_status("Z0_Missions.Missions.M_OwedMoneyDebt") >= 3:
                cigars = find_object("Object", "Arid_P.TheWorld:PersistentLevel.Main_Sequence.Missions.OwedMoney.WillowSeqEvent_MissionStatusChanged_0")
                apply_behavior = find_object("Object","Arid_P.TheWorld:PersistentLevel.Main_Sequence.Missions.OwedMoney.SeqAct_ApplyBehavior_1")
                cigars.OutputLinks[3].Links = [make_new_link(apply_behavior)]

            if get_mission_status("Z0_Missions.Missions.M_MissingTools") >= 1:
                links = find_object("Object", "Arid_Farmstead.TheWorld:PersistentLevel.Main_Sequence.SeqAct_Switch_0").OutputLinks[4]
                links.Links = [links.Links[1], links.Links[2]]
                tk_def = find_object('InteractiveNPCDefinition', 'gd_MissionNPCs.TKBaha')
                tk_def.CollisionType = 4
                tk = find_object('WillowInteractiveNPC','Arid_P.TheWorld:PersistentLevel.WillowInteractiveNPC_0')
                tk.bHidden = True

            if get_mission_status("Z0_Missions.Missions.M_MissingTools") == 4:
                ambush_spawns = find_object("Object", "Arid_Farmstead.TheWorld:PersistentLevel.Main_Sequence.WillowSeqEvent_MissionStatusChanged_3")
                ambush_spawns.OutputLinks = []


    def on_map_loaded_post(self):
        if get_randomizer_value() and get_loot_rando():    
            if get_mission_status("Z0_Missions.Missions.M_MissingTools") >= 1:
                tk = find_object('WillowInteractiveNPC','Arid_P.TheWorld:PersistentLevel.WillowInteractiveNPC_0')
                tk.DrawScale3D.X = 2
                tk.DrawScale3D.Y = 2
                tk.DrawScale3D.Z = 2
                dead_tk = find_object('SkeletalMeshActor','Arid_Farmstead.TheWorld:PersistentLevel.SkeletalMeshActor_0')
                waypoint = find_object('WillowWaypoint', 'Arid_P.TheWorld:PersistentLevel.WillowWaypoint_54')
                waypoint.WorldBodyAttachTo(dead_tk)
                tk.WorldBodyAttachTo(dead_tk)
            

            
class SkagGully(Map):
    name = "Arid_SkagGully_P"

    def on_map_loaded(self):
        nine_toes_replay = find_object("Object", "Arid_SkagGully_NineToes.TheWorld:PersistentLevel.Main_Sequence.WillowSeqEvent_MissionStatusChanged_1")
        nine_toes_toggle = find_object("Object", "Arid_SkagGully_NineToes.TheWorld:PersistentLevel.Main_Sequence.SeqAct_Toggle_0")
        nine_toes_replay.OutputLinks[3].Links = [make_new_link(nine_toes_toggle)]

        if get_randomizer_value() and get_loot_rando():
            if get_mission_status('Z0_Missions.Missions.M_BanditPresence1'):
                bandit_echo = find_object("Object", "Arid_SkagGully_P.TheWorld:PersistentLevel.Main_Sequence.WillowSeqEvent_MissionStatusChanged_1")
                apply_behavior = find_object("Object", "Arid_SkagGully_P.TheWorld:PersistentLevel.Main_Sequence.SeqAct_ApplyBehavior_74")
                bandit_echo.OutputLinks[3].Links = [make_new_link(apply_behavior)]


class LostCave(Map):
    name = "Arid_Cave_P"

    def on_map_loaded_post(self):
        io = find_object("WillowInteractiveObject", "Arid_Cave_P.TheWorld:PersistentLevel.WillowInteractiveObject_54")
        clappy = find_object("WillowAIPawn", "Arid_Cave_P.TheWorld:PersistentLevel.WillowAIPawn_3")
        waypoint = find_object('WillowWaypoint' , 'Arid_Cave_P.TheWorld:PersistentLevel.WillowWaypoint_0')

        io.WorldBodyAttachTo(clappy)
        waypoint.WorldBodyAttachTo(clappy)


class SledgesSafehouse(Map):
    name = "Arid_Bunker_P"

    def on_map_loaded_post(self):
        io = find_object("WillowInteractiveObject", 'Arid_Bunker_P.TheWorld:PersistentLevel.WillowInteractiveObject_10')
        clappy = find_object("WillowAIPawn", 'Arid_Bunker_P.TheWorld:PersistentLevel.WillowAIPawn_3')
        waypoint = find_object('WillowWaypoint', 'Arid_Bunker_P.TheWorld:PersistentLevel.WillowWaypoint_2')

        waypoint.WorldBodyAttachTo(clappy)
        io.WorldBodyAttachTo(clappy)


class DahlHeadlands(Map):
    name = "interlude_1_p"

    def on_map_loaded(self):
        mel_mission_disabler = find_object("Object", "interlude_1_p.TheWorld:PersistentLevel.Main_Sequence.MadMel.GateLogic.WillowSeqEvent_MissionObjectiveComplete_0")
        starting_mel_runners = find_object("Object", "interlude_1_p.TheWorld:PersistentLevel.Main_Sequence.MadMel.GateLogic.SeqAct_ActivateRemoteEvent_0")
        mel_mission_disabler.OutputLinks[0].Links = [make_new_link(starting_mel_runners)]
        

class NewHaven(Map):
    name = "scrap_newhaven_p"

    def on_map_loaded(self):
        if get_randomizer_value() and get_loot_rando():
            if get_mission_status("Z0_Missions.Missions.M_RefugeeTwoWrongs") == 4:
                journal = find_object("Object", "scrap_newhaven_p.TheWorld:PersistentLevel.Main_Sequence.Refugee.WillowSeqEvent_MissionStatusChanged_0")
                apply_behavior = find_object("Object", "scrap_newhaven_p.TheWorld:PersistentLevel.Main_Sequence.Refugee.SeqAct_ApplyBehavior_1")
                journal.OutputLinks[3].Links = [make_new_link(apply_behavior)]

    def on_map_loaded_post(self):
        if get_randomizer_value() and get_loot_rando():
            clappy = find_object('WillowAIPawn', 'scrap_newhaven_p.TheWorld:PersistentLevel.WillowAIPawn_3')
            io = find_object('WillowInteractiveObject', 'scrap_newhaven_p.TheWorld:PersistentLevel.WillowInteractiveObject_228')
            waypoint = find_object('WillowWaypoint' , 'scrap_newhaven_p.TheWorld:PersistentLevel.WillowWaypoint_7')

            io.WorldBodyAttachTo(clappy)
            waypoint.WorldBodyAttachTo(clappy)



class TetanusWarrens(Map):
    name = "Scrap_TrashCave_P"

    def on_map_loaded(self):
        weewee_mission_kismet =  find_object("Object", "Scrap_TrashCave_P.TheWorld:PersistentLevel.Main_Sequence.WillowSeqEvent_MissionStatusChanged_0")
        weewee_mission_kismet.OutputLinks[3].Links = weewee_mission_kismet.OutputLinks[1].Links

    def on_map_loaded_post(self):
        clappy = find_object('WillowAIPawn', 'Scrap_TrashCave_P.TheWorld:PersistentLevel.WillowAIPawn_34')
        io = find_object('WillowInteractiveObject', 'Scrap_TrashCave_P.TheWorld:PersistentLevel.WillowInteractiveObject_91')
        waypoint = find_object('WillowWaypoint' , 'Scrap_TrashCave_P.TheWorld:PersistentLevel.WillowWaypoint_2')

        io.WorldBodyAttachTo(clappy)
        waypoint.WorldBodyAttachTo(clappy)


class CrazyEarls(Map):
    name = "Scrap_Scrapyard_P"       

    def on_map_loaded_post(self):
        clappy = find_object('WillowAIPawn', 'Scrap_Scrapyard_P.TheWorld:PersistentLevel.WillowAIPawn_3')
        io = find_object('WillowInteractiveObject', 'Scrap_Scrapyard_P.TheWorld:PersistentLevel.WillowInteractiveObject_31')
        waypoint = find_object('WillowWaypoint' , 'Scrap_Scrapyard_P.TheWorld:PersistentLevel.WillowWaypoint_32')

        io.WorldBodyAttachTo(clappy)
        waypoint.WorldBodyAttachTo(clappy)


class RustCommonsEast(Map):
    name = "Trash_p"

    def on_map_loaded(self):
        jaynis_den = find_object('PopulationOpportunityDen','Trash_Aquaduct.TheWorld:PersistentLevel.PopulationOpportunityDen_8')
        jaynis_den.Aspect.MissionReactions.MissionStatusOpportunityReaction = (1,0,1,0)

        load_package("DedicatedDropsRando")
        bounty_board_io = find_object("InteractiveObjectDefinition","DedicatedDropsRando.MissionDirectors.Zone1_BrokenBountyBoard")
        bounty_board = find_object('WillowInteractiveObject', 'Trash_P.TheWorld:PersistentLevel.WillowInteractiveObject_6')
        bounty_board.InteractiveObjectDefinition = bounty_board_io


class KromsCanyon(Map):
    name = "Scrap_Canyon_P"

    def on_map_loaded_post(self):
        clappy = find_object('WillowAIPawn', 'Scrap_Canyon_P.TheWorld:PersistentLevel.WillowAIPawn_34')
        io = find_object('WillowInteractiveObject', 'Scrap_Canyon_P.TheWorld:PersistentLevel.WillowInteractiveObject_216')
        waypoint = find_object('WillowWaypoint' , 'Scrap_Canyon_P.TheWorld:PersistentLevel.WillowWaypoint_4')

        io.WorldBodyAttachTo(clappy)
        waypoint.WorldBodyAttachTo(clappy)


class TrashCoast(Map):
    name = "Scrap_TrashCoast_P"

    def on_map_loaded_post(self):
        clappy = find_object('WillowAIPawn', 'Scrap_TrashCoast_P.TheWorld:PersistentLevel.WillowAIPawn_3')
        io = find_object('WillowInteractiveObject', 'Scrap_TrashCoast_P.TheWorld:PersistentLevel.WillowInteractiveObject_34')
        waypoint = find_object('WillowWaypoint' , 'Scrap_TrashCoast_P.TheWorld:PersistentLevel.WillowWaypoint_34')

        io.WorldBodyAttachTo(clappy)
        waypoint.WorldBodyAttachTo(clappy)


class OldHaven(Map):
    name = "Scrap_OldHaven_P"

    def on_map_loaded(self):
        if get_randomizer_value() and get_loot_rando():
            treasure_mission = find_object('Object','Scrap_OldHaven_P.TheWorld:PersistentLevel.Main_Sequence.WillowSeqEvent_MissionStatusChanged_1')
            treasure_door = find_object('Object', 'Scrap_OldHaven_P.TheWorld:PersistentLevel.Main_Sequence.SeqAct_Interp_1')
            treasure_mission.OutputLinks[3].Links.append(make_new_link(treasure_door))

            dead_bandits = find_object('Object','Scrap_OldHaven_P.TheWorld:PersistentLevel.Main_Sequence.Dumpster.WillowSeqEvent_MissionStatusChanged_4')
            behavior = find_object('Object', 'Scrap_OldHaven_P.TheWorld:PersistentLevel.Main_Sequence.Dumpster.SeqAct_ApplyBehavior_1')
            dead_bandits.OutputLinks[3].Links = [make_new_link(behavior)]


class SaltFlats(Map):
    name = "Interlude_2_P"

    def on_map_loaded(self):
        final_artifact_mission_kismet = find_object('Object','Interlude_2_Digger.TheWorld:PersistentLevel.Main_Sequence.WillowSeqEvent_MissionStatusChanged_0')
        ramp_to_flynt = find_object('Object','Interlude_2_Digger.TheWorld:PersistentLevel.Main_Sequence.SeqAct_Delay_1')
        final_artifact_mission_kismet.OutputLinks[3].Links.append(make_new_link(ramp_to_flynt))

        elevator_trigger_0 = find_object('Object','Interlude_2_P.TheWorld:PersistentLevel.Main_Sequence.Digger.Elevators.SeqEvent_Used_0')
        elevator_trigger_1 = find_object('Object','Interlude_2_P.TheWorld:PersistentLevel.Main_Sequence.Digger.Elevators.SeqEvent_Used_1')
        elevator_trigger_0.ReTriggerDelay = 1
        elevator_trigger_1.ReTriggerDelay = 1

        elevator_up_matinee = find_object('Object','Interlude_2_P.TheWorld:PersistentLevel.Main_Sequence.Digger.Elevators.SeqAct_Interp_5')
        elevator_down_matinee = find_object('Object','Interlude_2_P.TheWorld:PersistentLevel.Main_Sequence.Digger.Elevators.SeqAct_Interp_2')
        
        play_speed = 1 if get_mission_status('Z1_Missions.Missions.M_FinalArtifact') != 4 else 2.5
        
        elevator_up_matinee.PlayRate = play_speed
        elevator_down_matinee.PlayRate = play_speed

    def on_map_loaded_post(self):
        clappy = find_object('WillowAIPawn', 'Interlude_2_DiggerCamp.TheWorld:PersistentLevel.WillowAIPawn_80')
        io = find_object('WillowInteractiveObject', 'Interlude_2_DiggerCamp.TheWorld:PersistentLevel.WillowInteractiveObject_34')
        waypoint = find_object('WillowWaypoint' , 'Interlude_2_DiggerCamp.TheWorld:PersistentLevel.WillowWaypoint_34')

        io.WorldBodyAttachTo(clappy)
        waypoint.WorldBodyAttachTo(clappy)



class TheBackdoor(Map):
    name = "Interlude_2_Cave_P"

    def on_map_loaded(self):
        level_loaded = find_object("Object", "Interlude_2_Cave_P.TheWorld:PersistentLevel.Main_Sequence.BossFight.SeqEvent_LevelLoaded_0")
        if get_mission_status("Z2_Missions.Missions.M_unknown") == 4:
            steele_matinee = find_object("Object", "Interlude_2_Cave_P.TheWorld:PersistentLevel.Main_Sequence.BossFight.SeqAct_Interp_0")
            level_loaded.OutputLinks[0].Links = steele_matinee.OutputLinks[0].Links
        else:
            bool_check = find_object("Object", "Interlude_2_Cave_P.TheWorld:PersistentLevel.Main_Sequence.BossFight.SeqCond_CompareBool_0")
            level_loaded.OutputLinks[0].Links = [make_new_link(bool_check)]
        

class TheVault(Map):
    name = "Waste_Vault_P"

    def on_map_loaded(self):
        destroyer_mission_kismet = find_object("Object", "Waste_Vault_Script.TheWorld:PersistentLevel.Main_Sequence.Stage1.WillowSeqEvent_MissionStatusChanged_3")
        destroyer_mission_kismet.OutputLinks[3].Links = [destroyer_mission_kismet.OutputLinks[1].Links[0]]
        
        teleporter_destination = find_object("Object", "Waste_Vault_P.TheWorld:PersistentLevel.Main_Sequence.Transitions.WillowSeqEvent_MissionStatusChanged_0")
        teleporter_destination.bEnabled = True if get_mission_status("Z2_Missions.Missions.M_FindTheVault") != 4 else False


class TheLumberyard(Map):
    name = "dlc1_mill_p"

    def on_map_loaded_post(self):
        clappy = find_object('WillowAIPawn', 'dlc1_mill_Dynamic.TheWorld:PersistentLevel.WillowAIPawn_50')
        io = find_object('WillowInteractiveObject', 'dlc1_mill_Dynamic.TheWorld:PersistentLevel.WillowInteractiveObject_228')
        waypoint = find_object('WillowWaypoint' , 'dlc1_mill_Dynamic.TheWorld:PersistentLevel.WillowWaypoint_7')

        io.WorldBodyAttachTo(clappy)
        waypoint.WorldBodyAttachTo(clappy)


class TheMill(Map):
    name = "dlc1_mill_boss_p"

    def on_map_loaded(self):
        ned_den = find_object('PopulationOpportunityDen','dlc1_mill_boss_p.TheWorld:PersistentLevel.PopulationOpportunityDen_5')
        ned_den.Aspect.MissionReactions.MissionStatusOpportunityReaction = (1,0,1,0)
        ned_death = find_object("Object", "dlc1_mill_boss_p.TheWorld:PersistentLevel.Main_Sequence.SeqEvent_Death_1")
        undead_ned_death = find_object("Object", "dlc1_mill_boss_p.TheWorld:PersistentLevel.Main_Sequence.SeqEvent_Death_0")
        if get_mission_status('dlc1_Missions.MainMissions.M_dlc1_KillNed') == 4:
            undead_ned_death.bEnabled = False
            ned_movie = find_object("Object", "dlc1_mill_boss_p.TheWorld:PersistentLevel.Main_Sequence.SeqAct_PlayBinkMovie_2")
            ned_bool = find_object("Object", "dlc1_mill_boss_p.TheWorld:PersistentLevel.Main_Sequence.SeqCond_CompareBool_0")
            
            ned_death.OutputLinks[0].Links = [
                                             ned_movie.OutputLinks[0].Links[0],
                                             ned_bool.OutputLinks[1].Links[0]
                                             ]
        else:
            undead_ned_death.bEnabled = True
            complete_ned_mission = find_object("Object", "dlc1_mill_boss_p.TheWorld:PersistentLevel.Main_Sequence.WillowSeqAct_CompleteMission_1")
            ned_death.OutputLinks[0].Links = [make_new_link(complete_ned_mission)]


class Underdome(Map):
    name = "dlc2_lobby_p"

    def on_map_loaded(self):
        if get_randomizer_value() and get_loot_rando():
            bounty_board = find_object('WillowInteractiveObject','dlc2_lobby_p.TheWorld:PersistentLevel.WillowInteractiveObject_34')
            hellburb = make_struct("MissionDirectorData", 
                                   MissionDefinition=find_object("MissionDefinition", "DedicatedDropsRando.Missions.Underdome.M_HellBurb"),
                                   bBeginsMission=True,
                                   bEndsMission=True)
            gully = make_struct("MissionDirectorData", 
                                   MissionDefinition=find_object("MissionDefinition", "DedicatedDropsRando.Missions.Underdome.M_Gully"),
                                   bBeginsMission=True,
                                   bEndsMission=True)
            angelic = make_struct("MissionDirectorData",
                                   MissionDefinition=find_object("MissionDefinition", "DedicatedDropsRando.Missions.Underdome.M_Angelic"),
                                   bBeginsMission=True,
                                   bEndsMission=True)
            main_mission = make_struct("MissionDirectorData",
                                   MissionDefinition=find_object('MissionDefinition', 'dlc2_missions.Missions.M_ClearArenas'),
                                   bBeginsMission=False,
                                   bEndsMission=True)

            bounty_board.MissionDirectives = [hellburb,gully,angelic,main_mission]

            load_package("DedicatedDropsRando")
            hellburb_io = find_object("InteractiveObjectDefinition", "DedicatedDropsRando.MapChangers.Underdome_MapChanger_Hellburb")
            hellburb_mapchanger = find_object('WillowInteractiveObject', 'dlc2_lobby_p.TheWorld:PersistentLevel.WillowInteractiveObject_5')
            hellburb_mapchanger.InteractiveObjectDefinition = hellburb_io

            gully_io = find_object("InteractiveObjectDefinition", "DedicatedDropsRando.MapChangers.Underdome_MapChanger_Gully")
            gully_mapchanger = find_object('WillowInteractiveObject', 'dlc2_lobby_p.TheWorld:PersistentLevel.WillowInteractiveObject_7')
            gully_mapchanger.InteractiveObjectDefinition = gully_io
            
            angelic_io = find_object("InteractiveObjectDefinition", "DedicatedDropsRando.MapChangers.Underdome_MapChanger_Angelic")
            angelic_mapchanger = find_object('WillowInteractiveObject', 'dlc2_lobby_p.TheWorld:PersistentLevel.WillowInteractiveObject_6')
            angelic_mapchanger.InteractiveObjectDefinition = angelic_io

            clear_areas = find_object("Object", "dlc2_lobby_p.TheWorld:PersistentLevel.Main_Sequence.WillowSeqEvent_MissionStatusChanged_0")
            clear_areas.OutputLinks[0].Links = []


class Hellburbia(Map):
    name = "dlc2_hellburb_p"

    def on_map_loaded(self):
        if get_randomizer_value() and get_loot_rando():
            mission_behavior = find_object("Object", "dlc2_hellburb_p.TheWorld:PersistentLevel.Main_Sequence.FightStructure.SeqAct_ApplyBehavior_3")
            mission_behavior.Behaviors[0].MissionDefinition = find_object("MissionDefinition", "DedicatedDropsRando.Missions.Underdome.M_HellBurb")
            mission_behavior.Behaviors[0].ObjectiveIndex = 0


class AngelicRuins(Map):
    name = "dlc2_ruins_p"

    def on_map_loaded(self):
        if get_randomizer_value() and get_loot_rando():
            mission_behavior = find_object("Object", "dlc2_ruins_p.TheWorld:PersistentLevel.Main_Sequence.FightStructure.SeqAct_ApplyBehavior_3")
            mission_behavior.Behaviors[0].MissionDefinition = find_object("MissionDefinition", "DedicatedDropsRando.Missions.Underdome.M_Angelic")
            mission_behavior.Behaviors[0].ObjectiveIndex = 0


class TheGully(Map):
    name = "dlc2_Gully_p"

    def on_map_loaded(self):
        if get_randomizer_value() and get_loot_rando():
            mission_behavior = find_object("Object", "dlc2_Gully_p.TheWorld:PersistentLevel.Main_Sequence.FightStructure.SeqAct_ApplyBehavior_1")
            mission_behavior.Behaviors[0].MissionDefinition = find_object("MissionDefinition", "DedicatedDropsRando.Missions.Underdome.M_Gully")
            mission_behavior.Behaviors[0].ObjectiveIndex = 0


class TBoneJunction(Map):
    name = "dlc3_HUB_p"

    def on_map_loaded(self):
        assassin_mission_kismet =  find_object("Object", "dlc3_HUB_Dynamic.TheWorld:PersistentLevel.Main_Sequence.Assassins.WillowSeqEvent_MissionStatusChanged_0")
        assassin_matinee =  find_object("Object", "dlc3_HUB_Dynamic.TheWorld:PersistentLevel.Main_Sequence.Assassins.SeqAct_Interp_0")
        assassin_mission_kismet.OutputLinks[3].Links = [make_new_link(assassin_matinee)]

        if get_randomizer_value() and get_loot_rando():
            if get_mission_status("dlc3_SideMissions.SideMissions.M_dlc3_Hitman") == 4:
                athena = find_object('WillowInteractiveNPC','dlc3_HUB_Dynamic.TheWorld:PersistentLevel.WillowInteractiveNPC_1')
                wanted_dead = find_object("MissionDefinition", "dlc3_SideMissions.SideMissions.M_dlc3_Hitman")
                already_added = False
                for mission in athena.MissionDirectives:
                    if mission.MissionDefinition == wanted_dead:
                        already_added = True
                        break
                if not already_added:
                    wanted_dead_directive = make_struct("MissionDirectorData",
                                    MissionDefinition=wanted_dead,
                                    bBeginsMission=True,
                                    bEndsMission=False)

                    athena.MissionDirectives.append(wanted_dead_directive)
    


class TheRidgeway(Map):
    name = "dlc3_NLanceStrip_p"

    def on_map_loaded(self):
        road_block_kismet = find_object("Object", "dlc3_NLanceStrip_Drive.TheWorld:PersistentLevel.Main_Sequence.WillowSeqEvent_MissionStatusChanged_0")
        bool_check = find_object("Object", "dlc3_NLanceStrip_Drive.TheWorld:PersistentLevel.Main_Sequence.SeqCond_CompareBool_0")
        road_block_kismet.OutputLinks[3].Links = [make_new_link(bool_check)]

        kyros_den = find_object('PopulationOpportunityDen','dlc3_NLanceStrip_Dynamic.TheWorld:PersistentLevel.PopulationOpportunityDen_12')
        kyros_den.Aspect.MissionReactions.MissionStatusOpportunityReaction = (1,0,1,0)

        typhon_den = find_object('PopulationOpportunityDen','dlc3_NLanceStrip_Dynamic.TheWorld:PersistentLevel.PopulationOpportunityDen_13')
        typhon_den.Aspect.MissionReactions.MissionStatusOpportunityReaction = (1,0,1,0)

        generic_assassins_den = find_object('PopulationOpportunityDen','dlc3_NLanceStrip_p.TheWorld:PersistentLevel.PopulationOpportunityDen_12')
        generic_assassins_den.Aspect.MissionReactions.MissionStatusOpportunityReaction = (1,0,1,0)


class DeepFathoms(Map):
    name = "dlc3_southlake_p"

    def on_map_loaded(self):
        assassin_mission_mission =  find_object("Object", "dlc3_SOUTHLAKE_dynamic.TheWorld:PersistentLevel.Main_Sequence.Assassins.WillowSeqEvent_MissionStatusChanged_0")
        assassin_mission_kismet = find_object("Object", "dlc3_SOUTHLAKE_dynamic.TheWorld:PersistentLevel.Main_Sequence.Assassins.SeqAct_Interp_0")
        assassin_mission_mission.OutputLinks[3].Links = [make_new_link(assassin_mission_kismet)]


class LockdownPalace(Map):
    name = "dlc3_prison_p"

    def on_map_loaded_post(self):
        clappy = find_object('WillowAIPawn', 'dlc3_prison_Dynamic.TheWorld:PersistentLevel.WillowAIPawn_0')
        io = find_object('WillowInteractiveObject', 'dlc3_prison_Dynamic.TheWorld:PersistentLevel.WillowInteractiveObject_12')
        waypoint = find_object('WillowWaypoint' , 'dlc3_prison_Dynamic.TheWorld:PersistentLevel.WillowWaypoint_4')

        io.WorldBodyAttachTo(clappy)
        waypoint.WorldBodyAttachTo(clappy)


class RoadsEnd(Map):
    name = "dlc3_gondola_p"

    def on_map_loaded(self):
        assassin_mission_kismet =  find_object("Object", "dlc3_gondola_Dynamic.TheWorld:PersistentLevel.Main_Sequence.Assassins.WillowSeqEvent_MissionObjectiveComplete_0")
        assassin_mission_kismet.bEnabled = get_mission_status('dlc3_SideMissions.SideMissions.M_dlc3_Hitman') != 4
        assassin_trigger_vol =  find_object("Object", "dlc3_gondola_Dynamic.TheWorld:PersistentLevel.Main_Sequence.Assassins.SeqEvent_Touch_0")
        assassin_trigger_vol.bEnabled = get_mission_status('dlc3_SideMissions.SideMissions.M_dlc3_Hitman') == 4
        
        generic_assassins_den = find_object('PopulationOpportunityDen','dlc3_gondola_dynamic.TheWorld:PersistentLevel.PopulationOpportunityDen_0')
        generic_assassins_den.Aspect.MissionReactions.MissionStatusOpportunityReaction = (1,0,1,0)

        
class HyperionDump(Map):
    name = "DLC4_Hyperion_Dump_p"

    def on_map_loaded(self):
        super_badass_mission_kismet = find_object("Object", "DLC4_Hyperion_Dump_p.TheWorld:PersistentLevel.Main_Sequence.WillowSeqEvent_MissionStatusChanged_5")
        super_badass_mission_kismet.OutputLinks[3].Links = super_badass_mission_kismet.OutputLinks[1].Links
        

class TartarusStation(Map):
    name = "DLC4_Tartarus_Station_p"        

    def on_map_loaded(self):
        if get_randomizer_value() and get_loot_rando():
            if get_mission_status('DLC4_Tartarus_Stat_Missions.SideMissions.M_dlc4_Repair_Trap_Clap') == 4:
                clappy_delete = find_object("Object", "DLC4_Tartarus_Station_p.TheWorld:PersistentLevel.Main_Sequence.SeqAct_Interp_28")
                clappy_delete.VariableLinks = []

                clap_mission =  find_object("Object", "DLC4_Tartarus_Station_p.TheWorld:PersistentLevel.Main_Sequence.WillowSeqEvent_MissionStatusChanged_6")
                loop = find_object("Object", "DLC4_Tartarus_Station_p.TheWorld:PersistentLevel.Main_Sequence.SeqAct_Interp_1")
                clap_mission.OutputLinks[3].Links.append(make_new_link(loop))
                for index, link in enumerate(clap_mission.OutputLinks[3].Links):
                    if link.LinkedOp.Class.Name == "SeqAct_ToggleHidden":
                        del clap_mission.OutputLinks[3].Links[index]
                        break

class SandersGorge(Map):
    name = "DLC4_Sanders_Gorge_p"

    def on_map_loaded(self):
        cluck_trap_mission_kismet = find_object("Object", "DLC4_Sanders_Gorge_p.TheWorld:PersistentLevel.Main_Sequence.Missions.WillowSeqEvent_MissionStatusChanged_5")
        cluck_trap_mission_kismet.OutputLinks[3].Links[0].LinkedOp = find_object("Object", "DLC4_Sanders_Gorge_p.TheWorld:PersistentLevel.Main_Sequence.Missions.SeqAct_Toggle_3")
        cluck_trap_mission_kismet.OutputLinks[3].Links[0].InputLinkIdx = 0

        cutscene_trigger_vol = find_object("Object", "DLC4_Sanders_Gorge_p.TheWorld:PersistentLevel.Main_Sequence.Missions.SeqEvent_Touch_2")
        cutscene_trigger_vol.bEnabled = get_mission_status('DLC4_Sanders_Gorge_Missions.MainMissions.M_dlc4_Finger_Lickin_Bad') != 4


class DividingFaults(Map):
    name = "DLC4_Dividing_Faults_p"

    def on_map_loaded(self):
        level_loaded = find_object("Object", "DLC4_Dividing_Faults_p.TheWorld:PersistentLevel.Main_Sequence.SeqEvent_LevelLoaded_4")
        level_loaded.OutputLinks[0].Links = []
        

class ScorchedSnakeCanyon(Map):
    name = "DLC4_SS_Canyon_p"

    def on_map_loaded(self):
        hive_mission_complete_kismet = find_object("Object", "DLC4_SS_Canyon_p.TheWorld:PersistentLevel.Main_Sequence.RakkHive_Logic.WillowSeqEvent_MissionObjectiveComplete_0")
        hive_mission_complete_kismet.bEnabled = False

        hive_mission_status_kismet = find_object("Object", "DLC4_SS_Canyon_p.TheWorld:PersistentLevel.Main_Sequence.RakkHive_Logic.WillowSeqEvent_MissionStatusChanged_1")
        hive_mission_status_kismet.OutputLinks[3].Links = hive_mission_status_kismet.OutputLinks[1].Links
        

class WaywardPass(Map):
    name = "DLC4_Wayward_Pass_p"

    def on_map_loaded(self):
        if get_mission_status("DLC4_Wayward_Pass_Missions.MainMissions.M_dlc4_OTCT_Reboot") == 4:
            knoxx_door_trigger = find_object("Object", "DLC4_Wayward_Pass_p.TheWorld:PersistentLevel.Main_Sequence.SeqEvent_Touch_0")
            knoxx_exit_matinee = find_object("Object", "DLC4_Wayward_Pass_p.TheWorld:PersistentLevel.Main_Sequence.SeqAct_Interp_4")
            zed_exit_matinee = find_object("Object", "DLC4_Wayward_Pass_p.TheWorld:PersistentLevel.Main_Sequence.SeqAct_Interp_7")
            steele_exit_matinee = find_object("Object", "DLC4_Wayward_Pass_p.TheWorld:PersistentLevel.Main_Sequence.SeqAct_Interp_0")
            knoxx_door_trigger.OutputLinks[0].Links.append(make_new_link(knoxx_exit_matinee))
            knoxx_door_trigger.OutputLinks[0].Links.append(make_new_link(zed_exit_matinee))
            knoxx_door_trigger.OutputLinks[0].Links.append(make_new_link(steele_exit_matinee))
        

class DLC4AridBadlands(Map):
    name = "DLC4_Arid_Badlands_p"

    def on_map_loaded(self):
        if get_mission_status("DLC4_Wayward_Pass_Missions.MainMissions.M_dlc4_OTCT_Reboot") == 4:
            minac_trigger = find_object('WillowTrigger','DLC4_Arid_Badlands_p.TheWorld:PersistentLevel.WillowTrigger_0')
            minac_trigger.CylinderComponent.CollisionHeight = 20000
            minac_trigger.CylinderComponent.CollisionRadius = 20000

            trigger_touch_kismet = find_object("Object", "DLC4_Arid_Badlands_p.TheWorld:PersistentLevel.Main_Sequence.MINAC_Fight.SeqEvent_Touch_35")
            bink_movie_kismet = find_object("Object", "DLC4_Arid_Badlands_p.TheWorld:PersistentLevel.Main_Sequence.MINAC_Fight.SeqAct_PlayBinkMovie_1")
            trigger_touch_kismet.OutputLinks[0].Links[0].LinkedOp = None
            for link in bink_movie_kismet.OutputLinks[0].Links:
                trigger_touch_kismet.OutputLinks[0].Links.append(link)
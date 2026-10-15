from dataclasses import dataclass
from enum import StrEnum, auto

class HintPrefix(StrEnum):
    COMMON = "Common"
    UNIQUE = "Unique"
    HYBRID = "Hybrid"
    LEGENDARY = "Legendary"
    PEARL = "Pearl"
    MAT2 = "Mat 2"
    MAT3 = "Mat 3"
    ELEMENTAL = "Elemental"
    UNSET = "Unset"

class HintSuffix(StrEnum):
    REPEATER = "Repeater"
    REVOLVER = "Revolver"
    MACHINEPISTOL = "Machine Pistol"
    ASHOTGUN = "Assault Shotgun"
    CSHOTGUN = "ASHOTGUN Shotgun"
    COMBATRIFLE = "Combat Rifle"
    MACHINEGUN = "Machine Gun"
    SMG = "SMG"
    AUTOSNIPER = "Auto Sniper"
    BOLTSNIPER = "Sniper"
    LAUNCHER = "Launcher"
    ERIDIAN = "Eridian"
    CLASSMOD = "Class Mod"
    SHIELD = "Shield"
    ARTIFACT = "Artifact"
    UNSET = "Unset"


def format_hint(prefix:HintPrefix, suffix:HintSuffix) -> str:
    match prefix:
        case HintPrefix.COMMON: 
            return f"<font color='#FFAAAA'>{prefix} {suffix}</font>"
        
        case HintPrefix.UNIQUE: 
            return f"<font color='#2F78FF'>{prefix} {suffix}</font>"
        
        case HintPrefix.HYBRID: 
            return f"<font color='#2F78FF'>{prefix} {suffix}</font>"
        
        case HintPrefix.LEGENDARY:
            return f"<font color='#DC7800'>{prefix} {suffix}</font>"
        
        case HintPrefix.PEARL:
            return f"<font color='#00FFFF'>{prefix} {suffix}</font>"

        case HintPrefix.MAT2:
            return f"<font color='#2F78FF'>{prefix} {suffix}</font>"
        
        case HintPrefix.MAT3:
            return f"<font color='#2F78FF'>{prefix} {suffix}</font>"
                
        case HintPrefix.ELEMENTAL:
            return f"<font color='#2F78FF'>{prefix} {suffix}</font>"
        
        case HintPrefix.UNSET:
            return f"<font color='#FFAAAA'>{prefix} {suffix}</font>"


@dataclass
class ItemData:
    item_path:str
    hint_prefix:HintPrefix
    hint_suffix:HintSuffix
    item_name:str
    material_type:str = ""

all_items = [
    ItemData("DedicatedDropsRando.Coms.Pools.Loyalty.Mat2.Pool_Champion_PeaceKeeper_Prof_CommonMan_Mat2", HintPrefix.MAT2, HintSuffix.CLASSMOD, 
             "Mat 2: Champion / Peace Keeper / Professional / Common Man"),
    ItemData("DedicatedDropsRando.Coms.Pools.Loyalty.Mat2.Pool_Gunman_Sharpshooter_Warrior_Tank_Mat2", HintPrefix.MAT2, HintSuffix.CLASSMOD, 
             "Mat 2: Gunman / Sharpshooter / Warrior / Tank"),
    ItemData("DedicatedDropsRando.Coms.Pools.Loyalty.Mat2.Pool_Patriot_Gunfighter_Specialist_Badass_Mat2", HintPrefix.MAT2, HintSuffix.CLASSMOD, 
             "Mat 2: Patriot/ Gunfighter / Specialist / Badass"),
    ItemData("DedicatedDropsRando.Coms.Pools.Loyalty.Mat3.Pool_Champion_PeaceKeeper_Prof_CommonMan_Mat3", HintPrefix.MAT3, HintSuffix.CLASSMOD, 
             "Mat 3: Champion / Peace Keeper / Professional / Common Man"),
    ItemData("DedicatedDropsRando.Coms.Pools.Loyalty.Mat3.Pool_Gunman_Sharpshooter_Warrior_Tank_Mat3", HintPrefix.MAT3, HintSuffix.CLASSMOD, 
             "Mat 3: Gunman / Sharpshooter / Warrior / Tank"),
    ItemData("DedicatedDropsRando.Coms.Pools.Loyalty.Mat3.Pool_Patriot_Gunfighter_Specialist_Badass_Mat3", HintPrefix.MAT3, HintSuffix.CLASSMOD, 
             "Mat 3: Patriot/ Gunfighter / Specialist / Badass"),

    ItemData("DedicatedDropsRando.Artifacts.Pool_Shock_Artifact", HintPrefix.ELEMENTAL, HintSuffix.ARTIFACT, "Shock Artifact"),
    ItemData("DedicatedDropsRando.Artifacts.Pool_Corrosive_Artifact", HintPrefix.ELEMENTAL, HintSuffix.ARTIFACT, "Corrosive Artifact"),
    ItemData("DedicatedDropsRando.Artifacts.Pool_Explosive_Artifact", HintPrefix.ELEMENTAL, HintSuffix.ARTIFACT, "Explosive Artifact"),
    ItemData("DedicatedDropsRando.Artifacts.Pool_Incendiary_Artifact", HintPrefix.ELEMENTAL, HintSuffix.ARTIFACT, "Incendiary Artifact"),
    ItemData("DedicatedDropsGear.Shields.Pools.Pool_IronClad", HintPrefix.PEARL, HintSuffix.SHIELD, "temp_item_name"),
    ItemData("DedicatedDropsGear.Shields.Pools.Pool_Omega", HintPrefix.PEARL, HintSuffix.SHIELD, "temp_item_name"),
    ItemData("DedicatedDropsGear.Shields.Pools.Pool_Rose", HintPrefix.PEARL, HintSuffix.SHIELD, "temp_item_name"),
    ItemData("DedicatedDropsPools.CustomPools.Bleeder_Nailer", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("DedicatedDropsPools.CustomPools.Hera_AthenasWisdom", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("DedicatedDropsPools.CustomPools.KingWeeWee_TheSpy", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("DedicatedDropsPools.CustomPools.Moe_LadiesFinger", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("DedicatedDropsPools.CustomPools.MothRakk_Blister", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("DedicatedDropsPools.CustomPools.Queen_Patton", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("DedicatedDropsPools.CustomPools.RakkHive_Leviathan", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("DedicatedDropsPools.CustomPools.Rakkinishu_TheSentinel", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("DedicatedDropsPools.CustomPools.SecretChest_Sniper_Rider", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("DedicatedDropsPools.CustomPools.SkagZilla_ElephantGun", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Hornet_TheDove", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("DedicatedDropsPools.CustomPools.Weapons_Unique_MotorHead", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("DedicatedDropsRando.Shields.ItemPool.Pool_CrackedSash", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.AShotgun.Pool_Butcher", HintPrefix.UNSET, HintSuffix.ASHOTGUN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.AShotgun.Pool_CruxCorro", HintPrefix.UNSET, HintSuffix.ASHOTGUN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.AShotgun.Pool_CruxExplo", HintPrefix.UNSET, HintSuffix.ASHOTGUN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.AShotgun.Pool_Hammer", HintPrefix.UNSET, HintSuffix.ASHOTGUN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.BoltSniper.Pool_Bessie", HintPrefix.UNSET, HintSuffix.BOLTSNIPER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.BoltSniper.Pool_Cyclops", HintPrefix.UNSET, HintSuffix.BOLTSNIPER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.BoltSniper.Pool_Cyclops_KyrosPower", HintPrefix.UNSET, HintSuffix.BOLTSNIPER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.BoltSniper.Pool_Skullmasher", HintPrefix.UNSET, HintSuffix.BOLTSNIPER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.BoltSniper.Pool_Surkov", HintPrefix.UNSET, HintSuffix.BOLTSNIPER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.BoltSniper.Pool_Volcano", HintPrefix.UNSET, HintSuffix.BOLTSNIPER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_Bulldog", HintPrefix.UNSET, HintSuffix.CSHOTGUN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_Bulldog", HintPrefix.UNSET, HintSuffix.CSHOTGUN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_Bulldog_TKsWave", HintPrefix.UNSET, HintSuffix.CSHOTGUN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_Defender", HintPrefix.UNSET, HintSuffix.CSHOTGUN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_FriendlyFire", HintPrefix.UNSET, HintSuffix.CSHOTGUN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_FriendlyFire_Boomstick", HintPrefix.UNSET, HintSuffix.CSHOTGUN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_Hydra", HintPrefix.UNSET, HintSuffix.CSHOTGUN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_Jackal", HintPrefix.UNSET, HintSuffix.CSHOTGUN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_Striker", HintPrefix.UNSET, HintSuffix.CSHOTGUN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_TKsWave", HintPrefix.UNSET, HintSuffix.CSHOTGUN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.CombatRifle.Pool_Avenger", HintPrefix.UNSET, HintSuffix.COMBATRIFLE, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.CombatRifle.Pool_Destroyer", HintPrefix.UNSET, HintSuffix.COMBATRIFLE, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.CombatRifle.Pool_Guardian", HintPrefix.UNSET, HintSuffix.COMBATRIFLE, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.CombatRifle.Pool_Raven", HintPrefix.UNSET, HintSuffix.COMBATRIFLE, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.ECannon.Pool_MegaCannon", HintPrefix.UNSET, HintSuffix.ERIDIAN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.ERifle.Pool_Firebomb", HintPrefix.UNSET, HintSuffix.ERIDIAN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.ERifle.Pool_SplatterGun", HintPrefix.UNSET, HintSuffix.ERIDIAN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.LMG.Pool_Bastard", HintPrefix.UNSET, HintSuffix.MACHINEGUN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.LMG.Pool_Draco", HintPrefix.UNSET, HintSuffix.MACHINEGUN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.LMG.Pool_Ogre", HintPrefix.UNSET, HintSuffix.MACHINEGUN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.LMG.Pool_Ogre_AjaxSpear", HintPrefix.UNSET, HintSuffix.MACHINEGUN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.LMG.Pool_Revolution", HintPrefix.UNSET, HintSuffix.MACHINEGUN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.LMG.Pool_Serpens", HintPrefix.UNSET, HintSuffix.MACHINEGUN, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Launchers.Pool_Mongol", HintPrefix.UNSET, HintSuffix.LAUNCHER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Launchers.Pool_Mongol", HintPrefix.UNSET, HintSuffix.LAUNCHER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Launchers.Pool_Nidhogg", HintPrefix.UNSET, HintSuffix.LAUNCHER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Launchers.Pool_Nidhogg", HintPrefix.UNSET, HintSuffix.LAUNCHER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Launchers.Pool_Redemption", HintPrefix.UNSET, HintSuffix.LAUNCHER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Launchers.Pool_Rhino", HintPrefix.UNSET, HintSuffix.LAUNCHER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Launchers.Pool_Rhino_TheRoaster", HintPrefix.UNSET, HintSuffix.LAUNCHER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Launchers.Pool_Undertaker", HintPrefix.UNSET, HintSuffix.LAUNCHER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.MP.Pool_Reaper", HintPrefix.UNSET, HintSuffix.MACHINEPISTOL, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.MP.Pool_Stalker", HintPrefix.UNSET, HintSuffix.MACHINEPISTOL, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.MP.Pool_Thanatos", HintPrefix.UNSET, HintSuffix.MACHINEPISTOL, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.MP.Pool_Thanatos", HintPrefix.UNSET, HintSuffix.MACHINEPISTOL, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.MP.Pool_Vengeance", HintPrefix.UNSET, HintSuffix.MACHINEPISTOL, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_ChiquitoAmigo", HintPrefix.UNSET, HintSuffix.REPEATER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Firehawk", HintPrefix.UNSET, HintSuffix.REPEATER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Gemini", HintPrefix.UNSET, HintSuffix.REPEATER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Gemini", HintPrefix.UNSET, HintSuffix.REPEATER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Hornet", HintPrefix.UNSET, HintSuffix.REPEATER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_InvaderPistol", HintPrefix.UNSET, HintSuffix.REPEATER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Nemesis", HintPrefix.UNSET, HintSuffix.REPEATER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Nemesis_Invader", HintPrefix.UNSET, HintSuffix.REPEATER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Protector", HintPrefix.UNSET, HintSuffix.REPEATER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Protector_ChiquitoAmigo", HintPrefix.UNSET, HintSuffix.REPEATER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Rebel", HintPrefix.UNSET, HintSuffix.REPEATER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_TheDove", HintPrefix.UNSET, HintSuffix.REPEATER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Troll", HintPrefix.UNSET, HintSuffix.REPEATER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Troll", HintPrefix.UNSET, HintSuffix.REPEATER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Violator", HintPrefix.UNSET, HintSuffix.REPEATER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Revolver.Pool_Anaconda", HintPrefix.UNSET, HintSuffix.REVOLVER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Revolver.Pool_Aries", HintPrefix.UNSET, HintSuffix.REVOLVER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Revolver.Pool_Chimera", HintPrefix.UNSET, HintSuffix.REVOLVER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Revolver.Pool_Defiler", HintPrefix.UNSET, HintSuffix.REVOLVER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Revolver.Pool_Defiler", HintPrefix.UNSET, HintSuffix.REVOLVER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Revolver.Pool_Equalizer", HintPrefix.UNSET, HintSuffix.REVOLVER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.Revolver.Pool_Unforgiven", HintPrefix.UNSET, HintSuffix.REVOLVER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.SMG.Pool_Bitch", HintPrefix.UNSET, HintSuffix.SMG, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.SMG.Pool_BoneShredder_Savior", HintPrefix.UNSET, HintSuffix.SMG, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.SMG.Pool_BoneShredder_Savior", HintPrefix.UNSET, HintSuffix.SMG, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.SMG.Pool_Gasher", HintPrefix.UNSET, HintSuffix.SMG, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.SMG.Pool_Hellfire", HintPrefix.UNSET, HintSuffix.SMG, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.SMG.Pool_Savior", HintPrefix.UNSET, HintSuffix.SMG, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.SMG.Pool_Savior", HintPrefix.UNSET, HintSuffix.SMG, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.SMG.Pool_Tsunami", HintPrefix.UNSET, HintSuffix.SMG, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.SMG.Pool_Wildcat", HintPrefix.UNSET, HintSuffix.SMG, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.SemiSniper.Pool_Cobra", HintPrefix.UNSET, HintSuffix.AUTOSNIPER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.SemiSniper.Pool_InvaderSniper", HintPrefix.UNSET, HintSuffix.AUTOSNIPER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.SemiSniper.Pool_Orion", HintPrefix.UNSET, HintSuffix.AUTOSNIPER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.SemiSniper.Pool_Orion", HintPrefix.UNSET, HintSuffix.AUTOSNIPER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.SemiSniper.Pool_Penetrator", HintPrefix.UNSET, HintSuffix.AUTOSNIPER, "temp_item_name"),
    ItemData("DedicatedDropsWeapons.Pools.SemiSniper.Pool_Penetrator_ReaversEdge", HintPrefix.UNSET, HintSuffix.AUTOSNIPER, "temp_item_name"),
    ItemData("dlc3_gd_itempools.CrimsonLance.Weapons_Unique_Knox", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("dlc3_gd_itempools.CrimsonLance.Weapons_Unique_Kyros", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("dlc3_gd_itempools.CrimsonLance.Weapons_Unique_Typhon", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("gd_itempools.CustomPools.KingWeeWee_Shield", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_BaronFlynt", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_BoneHead", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_BoneHead", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_JaynisKobb", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_Krom", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_MasterMcCloud", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_NineToes", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_OneEyedJack", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_Reaver", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_Sledge", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_TaylorKobb", HintPrefix.UNSET, HintSuffix.UNSET, "temp_item_name"),
]
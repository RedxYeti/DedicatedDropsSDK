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
    REPEATER = "Pistol"
    REVOLVER = "Pistol"
    MACHINEPISTOL = "Pistol"
    SHOTGUN = "Shotgun"
    COMBATRIFLE = "Assault Rifle"
    MACHINEGUN = "Assault Rifle"
    SMG = "SMG"
    SNIPER = "Sniper"
    LAUNCHER = "Launcher"
    ERIDIAN = "Eridian"
    CLASSMOD = "Class Mod"
    SHIELD = "Shield"
    ARTIFACT = "Artifact"
    WEAPON = "Weapon"
    ITEM = "Item"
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
    ItemData("DedicatedDropsRando.Coms.Pools.Loyalty.Mat2.Pool_Champion_PeaceKeeper_Prof_CommonMan_Mat2", HintPrefix.UNIQUE, HintSuffix.CLASSMOD, 
             "Mat 2: Champion / Peace Keeper / Professional / Common Man"),
    ItemData("DedicatedDropsRando.Coms.Pools.Loyalty.Mat2.Pool_Gunman_Sharpshooter_Warrior_Tank_Mat2", HintPrefix.UNIQUE, HintSuffix.CLASSMOD, 
             "Mat 2: Gunman / Sharpshooter / Warrior / Tank"),
    ItemData("DedicatedDropsRando.Coms.Pools.Loyalty.Mat2.Pool_Patriot_Gunfighter_Specialist_Badass_Mat2", HintPrefix.UNIQUE, HintSuffix.CLASSMOD, 
             "Mat 2: Patriot/ Gunfighter / Specialist / Badass"),
    ItemData("DedicatedDropsRando.Coms.Pools.Loyalty.Mat3.Pool_Champion_PeaceKeeper_Prof_CommonMan_Mat3", HintPrefix.UNIQUE, HintSuffix.CLASSMOD, 
             "Mat 3: Champion / Peace Keeper / Professional / Common Man"),
    ItemData("DedicatedDropsRando.Coms.Pools.Loyalty.Mat3.Pool_Gunman_Sharpshooter_Warrior_Tank_Mat3", HintPrefix.UNIQUE, HintSuffix.CLASSMOD, 
             "Mat 3: Gunman / Sharpshooter / Warrior / Tank"),
    ItemData("DedicatedDropsRando.Coms.Pools.Loyalty.Mat3.Pool_Patriot_Gunfighter_Specialist_Badass_Mat3", HintPrefix.UNIQUE, HintSuffix.CLASSMOD, 
             "Mat 3: Patriot/ Gunfighter / Specialist / Badass"),

    ItemData("DedicatedDropsRando.Artifacts.Pool_Shock_Artifact", HintPrefix.ELEMENTAL, HintSuffix.ARTIFACT, "Shock Artifact"),
    ItemData("DedicatedDropsRando.Artifacts.Pool_Corrosive_Artifact", HintPrefix.ELEMENTAL, HintSuffix.ARTIFACT, "Corrosive Artifact"),
    ItemData("DedicatedDropsRando.Artifacts.Pool_Explosive_Artifact", HintPrefix.ELEMENTAL, HintSuffix.ARTIFACT, "Explosive Artifact"),
    ItemData("DedicatedDropsRando.Artifacts.Pool_Incendiary_Artifact", HintPrefix.ELEMENTAL, HintSuffix.ARTIFACT, "Incendiary Artifact"),
    ItemData("DedicatedDropsGear.Shields.Pools.Pool_IronClad", HintPrefix.PEARL, HintSuffix.SHIELD, "IronClad"),
    ItemData("DedicatedDropsGear.Shields.Pools.Pool_Omega", HintPrefix.PEARL, HintSuffix.SHIELD, "Omega"),
    ItemData("DedicatedDropsGear.Shields.Pools.Pool_Rose", HintPrefix.PEARL, HintSuffix.SHIELD, "Rose"),
    ItemData("DedicatedDropsPools.CustomPools.Bleeder_Nailer", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Nailer"),
    ItemData("DedicatedDropsPools.CustomPools.Hera_AthenasWisdom", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Athena's Wisdom"),
    ItemData("DedicatedDropsPools.CustomPools.KingWeeWee_TheSpy", HintPrefix.UNIQUE, HintSuffix.WEAPON, "The Spy"),
    ItemData("DedicatedDropsPools.CustomPools.Moe_LadiesFinger", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Lady Finger"),
    ItemData("DedicatedDropsPools.CustomPools.MothRakk_Blister", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Blister"),
    ItemData("DedicatedDropsPools.CustomPools.Queen_Patton", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Patton"),
    ItemData("DedicatedDropsPools.CustomPools.RakkHive_Leviathan", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Leviathan"),
    ItemData("DedicatedDropsPools.CustomPools.Rakkinishu_TheSentinel", HintPrefix.UNIQUE, HintSuffix.WEAPON, "The Sentinel"),
    ItemData("DedicatedDropsPools.CustomPools.SecretChest_Sniper_Rider", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Rider"),
    ItemData("DedicatedDropsPools.CustomPools.SkagZilla_ElephantGun", HintPrefix.UNIQUE, HintSuffix.WEAPON, "ElephantGun"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Hornet_TheDove", HintPrefix.HYBRID, HintSuffix.WEAPON, "The Dove/Hornet"),
    ItemData("DedicatedDropsPools.CustomPools.Weapons_Unique_MotorHead", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Chopper"),
    ItemData("DedicatedDropsRando.Shields.ItemPool.Pool_CrackedSash", HintPrefix.UNIQUE, HintSuffix.ITEM, "CrackedSash"),
    ItemData("DedicatedDropsWeapons.Pools.AShotgun.Pool_Butcher", HintPrefix.LEGENDARY, HintSuffix.SHOTGUN, "Butcher"),
    ItemData("DedicatedDropsWeapons.Pools.AShotgun.Pool_CruxCorro", HintPrefix.LEGENDARY, HintSuffix.SHOTGUN, "Crux (Corrosive)"),
    ItemData("DedicatedDropsWeapons.Pools.AShotgun.Pool_CruxExplo", HintPrefix.LEGENDARY, HintSuffix.SHOTGUN, "Crux (Explosive)"),
    ItemData("DedicatedDropsWeapons.Pools.AShotgun.Pool_Hammer", HintPrefix.LEGENDARY, HintSuffix.SHOTGUN, "Hammer"),
    ItemData("DedicatedDropsWeapons.Pools.BoltSniper.Pool_Bessie", HintPrefix.PEARL, HintSuffix.SNIPER, "Bessie"),
    ItemData("DedicatedDropsWeapons.Pools.BoltSniper.Pool_Cyclops", HintPrefix.LEGENDARY, HintSuffix.SNIPER, "Cyclops"),
    ItemData("DedicatedDropsWeapons.Pools.BoltSniper.Pool_Cyclops_KyrosPower", HintPrefix.HYBRID, HintSuffix.WEAPON, "KyrosPower/Cyclops"),
    ItemData("DedicatedDropsWeapons.Pools.BoltSniper.Pool_Skullmasher", HintPrefix.LEGENDARY, HintSuffix.SNIPER, "Skullmasher"),
    ItemData("DedicatedDropsWeapons.Pools.BoltSniper.Pool_Surkov", HintPrefix.LEGENDARY, HintSuffix.SNIPER, "Surkov"),
    ItemData("DedicatedDropsWeapons.Pools.BoltSniper.Pool_Volcano", HintPrefix.LEGENDARY, HintSuffix.SNIPER, "Volcano"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_Bulldog", HintPrefix.LEGENDARY, HintSuffix.SHOTGUN, "Bulldog"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_Bulldog_TKsWave", HintPrefix.HYBRID, HintSuffix.WEAPON, "Bulldog/TKsWave"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_Defender", HintPrefix.LEGENDARY, HintSuffix.SHOTGUN, "Defender"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_FriendlyFire", HintPrefix.LEGENDARY, HintSuffix.SHOTGUN, "Friendly Fire"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_FriendlyFire_Boomstick", HintPrefix.HYBRID, HintSuffix.WEAPON, "Boomstick/FriendlyFire"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_Hydra", HintPrefix.LEGENDARY, HintSuffix.SHOTGUN, "Hydra"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_Jackal", HintPrefix.PEARL, HintSuffix.SHOTGUN, "Jackal"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_Striker", HintPrefix.LEGENDARY, HintSuffix.SHOTGUN, "Striker"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_TKsWave", HintPrefix.UNIQUE, HintSuffix.WEAPON, "T.K.s Wave"),
    ItemData("DedicatedDropsWeapons.Pools.CombatRifle.Pool_Avenger", HintPrefix.PEARL, HintSuffix.COMBATRIFLE, "Avenger"),
    ItemData("DedicatedDropsWeapons.Pools.CombatRifle.Pool_Destroyer", HintPrefix.LEGENDARY, HintSuffix.COMBATRIFLE, "Destroyer"),
    ItemData("DedicatedDropsWeapons.Pools.CombatRifle.Pool_Guardian", HintPrefix.LEGENDARY, HintSuffix.COMBATRIFLE, "Guardian"),
    ItemData("DedicatedDropsWeapons.Pools.CombatRifle.Pool_Raven", HintPrefix.LEGENDARY, HintSuffix.COMBATRIFLE, "Raven"),
    ItemData("DedicatedDropsWeapons.Pools.ECannon.Pool_MegaCannon", HintPrefix.LEGENDARY, HintSuffix.ERIDIAN, "Mega Cannon"),
    ItemData("DedicatedDropsWeapons.Pools.ERifle.Pool_Firebomb", HintPrefix.LEGENDARY, HintSuffix.ERIDIAN, "Firebomb"),
    ItemData("DedicatedDropsWeapons.Pools.ERifle.Pool_SplatterGun", HintPrefix.LEGENDARY, HintSuffix.ERIDIAN, "Splatter Gun"),
    ItemData("DedicatedDropsWeapons.Pools.LMG.Pool_Bastard", HintPrefix.LEGENDARY, HintSuffix.MACHINEGUN, "Bastard"),
    ItemData("DedicatedDropsWeapons.Pools.LMG.Pool_Draco", HintPrefix.LEGENDARY, HintSuffix.MACHINEGUN, "Draco"),
    ItemData("DedicatedDropsWeapons.Pools.LMG.Pool_Ogre", HintPrefix.LEGENDARY, HintSuffix.MACHINEGUN, "Ogre"),
    ItemData("DedicatedDropsWeapons.Pools.LMG.Pool_Ogre_AjaxSpear", HintPrefix.HYBRID, HintSuffix.WEAPON, "AjaxSpear/Ogre"),
    ItemData("DedicatedDropsWeapons.Pools.LMG.Pool_Revolution", HintPrefix.LEGENDARY, HintSuffix.MACHINEGUN, "Revolution"),
    ItemData("DedicatedDropsWeapons.Pools.LMG.Pool_Serpens", HintPrefix.PEARL, HintSuffix.MACHINEGUN, "Serpens"),
    ItemData("DedicatedDropsWeapons.Pools.Launchers.Pool_Mongol", HintPrefix.LEGENDARY, HintSuffix.LAUNCHER, "Mongol"),
    ItemData("DedicatedDropsWeapons.Pools.Launchers.Pool_Nidhogg", HintPrefix.LEGENDARY, HintSuffix.LAUNCHER, "Nidhogg"),
    ItemData("DedicatedDropsWeapons.Pools.Launchers.Pool_Redemption", HintPrefix.LEGENDARY, HintSuffix.LAUNCHER, "Redemption"),
    ItemData("DedicatedDropsWeapons.Pools.Launchers.Pool_Rhino", HintPrefix.LEGENDARY, HintSuffix.LAUNCHER, "Rhino"),
    ItemData("DedicatedDropsWeapons.Pools.Launchers.Pool_Rhino_TheRoaster", HintPrefix.HYBRID, HintSuffix.WEAPON, "TheRoaster/Rhino"),
    ItemData("DedicatedDropsWeapons.Pools.Launchers.Pool_Undertaker", HintPrefix.LEGENDARY, HintSuffix.LAUNCHER, "Undertaker"),
    ItemData("DedicatedDropsWeapons.Pools.MP.Pool_Reaper", HintPrefix.LEGENDARY, HintSuffix.MACHINEPISTOL, "Reaper"),
    ItemData("DedicatedDropsWeapons.Pools.MP.Pool_Stalker", HintPrefix.PEARL, HintSuffix.MACHINEPISTOL, "Stalker"),
    ItemData("DedicatedDropsWeapons.Pools.MP.Pool_Thanatos", HintPrefix.LEGENDARY, HintSuffix.MACHINEPISTOL, "Thanatos"),
    ItemData("DedicatedDropsWeapons.Pools.MP.Pool_Vengeance", HintPrefix.LEGENDARY, HintSuffix.MACHINEPISTOL, "Vengeance"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_ChiquitoAmigo", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Chiquito Amigo"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Firehawk", HintPrefix.LEGENDARY, HintSuffix.REPEATER, "Firehawk"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Gemini", HintPrefix.LEGENDARY, HintSuffix.REPEATER, "Gemini"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Hornet", HintPrefix.LEGENDARY, HintSuffix.REPEATER, "Hornet"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_InvaderPistol", HintPrefix.LEGENDARY, HintSuffix.REPEATER, "Invader (Pistol)"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Nemesis", HintPrefix.LEGENDARY, HintSuffix.REPEATER, "Nemesis"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Nemesis_Invader", HintPrefix.HYBRID, HintSuffix.WEAPON, "Nemesis/Invader"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Protector", HintPrefix.LEGENDARY, HintSuffix.REPEATER, "Protector"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Protector_ChiquitoAmigo", HintPrefix.HYBRID, HintSuffix.WEAPON, "Chiquito Amigo/Protector"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Rebel", HintPrefix.LEGENDARY, HintSuffix.REPEATER, "Rebel"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_TheDove", HintPrefix.UNIQUE, HintSuffix.WEAPON, "The Dove"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Troll", HintPrefix.LEGENDARY, HintSuffix.REPEATER, "Troll"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Violator", HintPrefix.LEGENDARY, HintSuffix.REPEATER, "Violator"),
    ItemData("DedicatedDropsWeapons.Pools.Revolver.Pool_Anaconda", HintPrefix.LEGENDARY, HintSuffix.REVOLVER, "Anaconda"),
    ItemData("DedicatedDropsWeapons.Pools.Revolver.Pool_Aries", HintPrefix.PEARL, HintSuffix.REVOLVER, "Aries"),
    ItemData("DedicatedDropsWeapons.Pools.Revolver.Pool_Chimera", HintPrefix.LEGENDARY, HintSuffix.REVOLVER, "Chimera"),
    ItemData("DedicatedDropsWeapons.Pools.Revolver.Pool_Defiler", HintPrefix.LEGENDARY, HintSuffix.REVOLVER, "Defiler"),
    ItemData("DedicatedDropsWeapons.Pools.Revolver.Pool_Equalizer", HintPrefix.LEGENDARY, HintSuffix.REVOLVER, "Equalizer"),
    ItemData("DedicatedDropsWeapons.Pools.Revolver.Pool_Unforgiven", HintPrefix.LEGENDARY, HintSuffix.REVOLVER, "Unforgiven"),
    ItemData("DedicatedDropsWeapons.Pools.SMG.Pool_Bitch", HintPrefix.LEGENDARY, HintSuffix.SMG, "Bitch"),
    ItemData("DedicatedDropsWeapons.Pools.SMG.Pool_BoneShredder_Savior", HintPrefix.HYBRID, HintSuffix.WEAPON, "Bone Shredder/Savior"),
    ItemData("DedicatedDropsWeapons.Pools.SMG.Pool_Gasher", HintPrefix.LEGENDARY, HintSuffix.SMG, "Gasher"),
    ItemData("DedicatedDropsWeapons.Pools.SMG.Pool_Hellfire", HintPrefix.LEGENDARY, HintSuffix.SMG, "Hellfire"),
    ItemData("DedicatedDropsWeapons.Pools.SMG.Pool_Savior", HintPrefix.LEGENDARY, HintSuffix.SMG, "Savior"),
    ItemData("DedicatedDropsWeapons.Pools.SMG.Pool_Tsunami", HintPrefix.PEARL, HintSuffix.SMG, "Tsunami"),
    ItemData("DedicatedDropsWeapons.Pools.SMG.Pool_Wildcat", HintPrefix.LEGENDARY, HintSuffix.SMG, "Wildcat"),
    ItemData("DedicatedDropsWeapons.Pools.SemiSniper.Pool_Cobra", HintPrefix.LEGENDARY, HintSuffix.SNIPER, "Cobra"),
    ItemData("DedicatedDropsWeapons.Pools.SemiSniper.Pool_InvaderSniper", HintPrefix.LEGENDARY, HintSuffix.SNIPER, "Invader (Sniper)"),
    ItemData("DedicatedDropsWeapons.Pools.SemiSniper.Pool_Orion", HintPrefix.LEGENDARY, HintSuffix.SNIPER, "Orion"),
    ItemData("DedicatedDropsWeapons.Pools.SemiSniper.Pool_Penetrator", HintPrefix.LEGENDARY, HintSuffix.SNIPER, "Penetrator"),
    ItemData("DedicatedDropsWeapons.Pools.SemiSniper.Pool_Penetrator_ReaversEdge", HintPrefix.HYBRID, HintSuffix.WEAPON, "Reavers Edge/Penetrator"),
    ItemData("dlc3_gd_itempools.CrimsonLance.Weapons_Unique_Knox", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Knoxx's Gold"),
    ItemData("dlc3_gd_itempools.CrimsonLance.Weapons_Unique_Kyros", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Kyro's Power"),
    ItemData("dlc3_gd_itempools.CrimsonLance.Weapons_Unique_Typhon", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Typoon"),
    ItemData("gd_itempools.CustomPools.KingWeeWee_Shield", HintPrefix.UNIQUE, HintSuffix.ITEM, "Wee Wee's Super Booster"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_BaronFlynt", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Boomstick"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_BoneHead", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Bone Shredder"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_JaynisKobb", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Meat Grinder"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_Krom", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Krom's Sidearm"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_MasterMcCloud", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Cannon"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_NineToes", HintPrefix.UNIQUE, HintSuffix.WEAPON, "The Clipper"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_OneEyedJack", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Madjack"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_Reaver", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Reaver's Edge"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_Sledge", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Sledge's Shotgun"),
    ItemData("gd_itempools_custom.CustomWeapons.Weapons_TaylorKobb", HintPrefix.UNIQUE, HintSuffix.WEAPON, "The Roaster"),
]

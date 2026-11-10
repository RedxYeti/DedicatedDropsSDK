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
    PISTOL = "Pistol"
    SHOTGUN = "Shotgun"
    COMBATRIFLE = "Assault Rifle"
    MACHINEGUN = "Assault Rifle"
    ASSAULTRIFLE = "Assault Rifle"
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
            return f"<font color='#FFD6BD'>{prefix} {suffix}</font>"
        
        case HintPrefix.UNIQUE: 
            return f"<font color='#FF1100'>{prefix} {suffix}</font>"
        
        case HintPrefix.HYBRID: 
            return f"<font color='#FF0088'>{prefix} {suffix}</font>"
        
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

all_items = [
    ItemData("DedicatedDropsRando.Coms.Pools.Loyalty.Mat2.Pool_Champion_PeaceKeeper_Prof_CommonMan_Mat2", HintPrefix.UNIQUE, HintSuffix.CLASSMOD, 
             "Mat 2: Champion / Peace Keeper / Professional / Common Man"),
    ItemData("DedicatedDropsRando.Coms.Pools.Loyalty.Mat3.Pool_Champion_PeaceKeeper_Prof_CommonMan_Mat3", HintPrefix.UNIQUE, HintSuffix.CLASSMOD, 
             "Mat 3: Champion / Peace Keeper / Professional / Common Man"),

    ItemData("DedicatedDropsRando.Coms.Pools.Loyalty.Mat2.Pool_Gunman_Sharpshooter_Warrior_Tank_Mat2", HintPrefix.UNIQUE, HintSuffix.CLASSMOD, 
             "Mat 2: Gunman / Sharpshooter / Warrior / Tank"),
    ItemData("DedicatedDropsRando.Coms.Pools.Loyalty.Mat3.Pool_Gunman_Sharpshooter_Warrior_Tank_Mat3", HintPrefix.UNIQUE, HintSuffix.CLASSMOD, 
             "Mat 3: Gunman / Sharpshooter / Warrior / Tank"),

    ItemData("DedicatedDropsRando.Coms.Pools.Loyalty.Mat2.Pool_Patriot_Gunfighter_Specialist_Badass_Mat2", HintPrefix.UNIQUE, HintSuffix.CLASSMOD, 
             "Mat 2: Patriot / Gunfighter / Specialist / Badass"),
    ItemData("DedicatedDropsRando.Coms.Pools.Loyalty.Mat3.Pool_Patriot_Gunfighter_Specialist_Badass_Mat3", HintPrefix.UNIQUE, HintSuffix.CLASSMOD, 
             "Mat 3: Patriot / Gunfighter / Specialist / Badass"),

    ItemData("DedicatedDropsRando.Coms.Pools.NonLoyalty.Mat2.Pool_Marine_Truxican_Spectre_Ogre_Mat2", HintPrefix.UNIQUE, HintSuffix.CLASSMOD, 
             "Mat 2: Marine / Truxican / Spectre / Ogre"),
    ItemData("DedicatedDropsRando.Coms.Pools.NonLoyalty.Mat3.Pool_Marine_Truxican_Spectre_Ogre_Mat3", HintPrefix.UNIQUE, HintSuffix.CLASSMOD, 
             "Mat 3: Marine / Truxican / Spectre / Ogre"),

    ItemData("DedicatedDropsRando.Coms.Pools.Common.Mat2.Pool_Mat2_Commando_Assassin_Catalyst_Berserker", HintPrefix.COMMON, HintSuffix.CLASSMOD, 
             "Mat 2: Commando / Assassin / Catalyst / Berserker"),
    ItemData("DedicatedDropsRando.Coms.Pools.Common.Mat3.Pool_Mat3_Commando_Assassin_Catalyst_Berserker", HintPrefix.COMMON, HintSuffix.CLASSMOD, 
             "Mat 3: Commando / Assassin / Catalyst / Berserker"),

    ItemData("DedicatedDropsRando.Coms.Pools.Common.Mat2.Pool_Mat2_HeavyGunner_Gunslinger_Defender_BlastMaster", HintPrefix.COMMON, HintSuffix.CLASSMOD, 
             "Mat 2: Heavy Gunner / Gunslinger / Defender / Blast Master"),
    ItemData("DedicatedDropsRando.Coms.Pools.Common.Mat3.Pool_Mat3_HeavyGunner_Gunslinger_Defender_BlastMaster", HintPrefix.COMMON, HintSuffix.CLASSMOD, 
             "Mat 3: Heavy Gunner / Gunslinger / Defender / Blast Master"),

    ItemData("DedicatedDropsRando.Coms.Pools.Common.Mat2.Pool_Mat2_Leader_Hunter_Firefly_Bombardier", HintPrefix.COMMON, HintSuffix.CLASSMOD, 
             "Mat 2: Leader / Hunter / Firefly / Bombardier"),
    ItemData("DedicatedDropsRando.Coms.Pools.Common.Mat3.Pool_Mat3_Leader_Hunter_Firefly_Bombardier", HintPrefix.COMMON, HintSuffix.CLASSMOD, 
             "Mat 3: Leader / Hunter / Firefly / Bombardier"),

    ItemData("DedicatedDropsRando.Coms.Pools.Common.Mat2.Pool_Mat2_Rifleman_Ranger_Mercenary_Centurion", HintPrefix.COMMON, HintSuffix.CLASSMOD, 
             "Mat 2: Rifleman / Ranger / Mercenary / Centurion"),
    ItemData("DedicatedDropsRando.Coms.Pools.Common.Mat3.Pool_Mat3_Rifleman_Ranger_Mercenary_Centurion", HintPrefix.COMMON, HintSuffix.CLASSMOD, 
             "Mat 3: Rifleman / Ranger / Mercenary / Centurion"),

    ItemData("DedicatedDropsRando.Coms.Pools.Common.Mat2.Pool_Mat2_ShockTrooper_Scavenger_Plaguebearer_Skirmisher", HintPrefix.COMMON, HintSuffix.CLASSMOD, 
             "Mat 2: Shock Trooper / Scavenger / Plaguebearer / Skirmisher"),
    ItemData("DedicatedDropsRando.Coms.Pools.Common.Mat3.Pool_Mat3_ShockTrooper_Scavenger_Plaguebearer_Skirmisher", HintPrefix.COMMON, HintSuffix.CLASSMOD, 
             "Mat 3: Shock Trooper / Scavenger / Plaguebearer / Skirmisher"),

    ItemData("DedicatedDropsRando.Coms.Pools.Common.Mat2.Pool_Mat2_SupportGunner_Sniper_Tempest_Titan", HintPrefix.COMMON, HintSuffix.CLASSMOD, 
             "Mat 2: Support Gunner / Sniper / Tempest / Titan"),
    ItemData("DedicatedDropsRando.Coms.Pools.Common.Mat3.Pool_Mat3_SupportGunner_Sniper_Tempest_Titan", HintPrefix.COMMON, HintSuffix.CLASSMOD, 
             "Mat 3: Support Gunner / Sniper / Tempest / Titan"),

    ItemData("DedicatedDropsRando.Coms.Pools.Common.Mat2.Pool_Mat2_Tactician_Survivor_Tormentor_Warmonger", HintPrefix.COMMON, HintSuffix.CLASSMOD, 
             "Mat 2: Tactician / Survivor / Tormentor / Warmonger"),
    ItemData("DedicatedDropsRando.Coms.Pools.Common.Mat2.Pool_Mat2_Tactician_Survivor_Tormentor_Warmonger", HintPrefix.COMMON, HintSuffix.CLASSMOD, 
             "Mat 3: Tactician / Survivor / Tormentor / Warmonger"),

    ItemData("DedicatedDropsGear.Shields.Pools.Pool_IronClad", HintPrefix.PEARL, HintSuffix.SHIELD, "Ironclad"),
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
    ItemData("DedicatedDropsRando.Shields.ItemPool.Pool_CrackedSash", HintPrefix.UNIQUE, HintSuffix.ITEM, "Cracked Sash"),
    ItemData("DedicatedDropsWeapons.Pools.AShotgun.Pool_Butcher", HintPrefix.LEGENDARY, HintSuffix.SHOTGUN, "Butcher"),
    ItemData("DedicatedDropsWeapons.Pools.AShotgun.Pool_CruxCorro", HintPrefix.LEGENDARY, HintSuffix.SHOTGUN, "Crux (Corrosive)"),
    ItemData("DedicatedDropsWeapons.Pools.AShotgun.Pool_CruxExplo", HintPrefix.LEGENDARY, HintSuffix.SHOTGUN, "Crux (Explosive)"),
    ItemData("DedicatedDropsWeapons.Pools.AShotgun.Pool_Hammer", HintPrefix.LEGENDARY, HintSuffix.SHOTGUN, "Hammer"),
    ItemData("DedicatedDropsWeapons.Pools.BoltSniper.Pool_Bessie", HintPrefix.PEARL, HintSuffix.SNIPER, "Bessie"),
    ItemData("DedicatedDropsWeapons.Pools.BoltSniper.Pool_Cyclops", HintPrefix.LEGENDARY, HintSuffix.SNIPER, "Cyclops"),
    ItemData("DedicatedDropsWeapons.Pools.BoltSniper.Pool_Cyclops_KyrosPower", HintPrefix.HYBRID, HintSuffix.WEAPON, "Kyro's Power/Cyclops"),
    ItemData("DedicatedDropsWeapons.Pools.BoltSniper.Pool_Skullmasher", HintPrefix.LEGENDARY, HintSuffix.SNIPER, "Skullmasher"),
    ItemData("DedicatedDropsWeapons.Pools.BoltSniper.Pool_Surkov", HintPrefix.LEGENDARY, HintSuffix.SNIPER, "Surkov"),
    ItemData("DedicatedDropsWeapons.Pools.BoltSniper.Pool_Volcano", HintPrefix.LEGENDARY, HintSuffix.SNIPER, "Volcano"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_Bulldog", HintPrefix.LEGENDARY, HintSuffix.SHOTGUN, "Bulldog"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_Bulldog_TKsWave", HintPrefix.HYBRID, HintSuffix.WEAPON, "Bulldog/T.K.s Wave"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_Defender", HintPrefix.LEGENDARY, HintSuffix.SHOTGUN, "Defender"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_FriendlyFire", HintPrefix.LEGENDARY, HintSuffix.SHOTGUN, "Friendly Fire"),
    ItemData("DedicatedDropsWeapons.Pools.CShotgun.Pool_FriendlyFire_Boomstick", HintPrefix.HYBRID, HintSuffix.WEAPON, "Boomstick/Friendly Fire"),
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
    ItemData("DedicatedDropsWeapons.Pools.LMG.Pool_Ogre_AjaxSpear", HintPrefix.HYBRID, HintSuffix.WEAPON, "Ajax Spear/Ogre"),
    ItemData("DedicatedDropsWeapons.Pools.LMG.Pool_Revolution", HintPrefix.LEGENDARY, HintSuffix.MACHINEGUN, "Revolution"),
    ItemData("DedicatedDropsWeapons.Pools.LMG.Pool_Serpens", HintPrefix.PEARL, HintSuffix.MACHINEGUN, "Serpens"),
    ItemData("DedicatedDropsWeapons.Pools.Launchers.Pool_Mongol", HintPrefix.LEGENDARY, HintSuffix.LAUNCHER, "Mongol"),
    ItemData("DedicatedDropsWeapons.Pools.Launchers.Pool_Nidhogg", HintPrefix.LEGENDARY, HintSuffix.LAUNCHER, "Nidhogg"),
    ItemData("DedicatedDropsWeapons.Pools.Launchers.Pool_Redemption", HintPrefix.LEGENDARY, HintSuffix.LAUNCHER, "Redemption"),
    ItemData("DedicatedDropsWeapons.Pools.Launchers.Pool_Rhino", HintPrefix.LEGENDARY, HintSuffix.LAUNCHER, "Rhino"),
    ItemData("DedicatedDropsWeapons.Pools.Launchers.Pool_Rhino_TheRoaster", HintPrefix.HYBRID, HintSuffix.WEAPON, "The Roaster/Rhino"),
    ItemData("DedicatedDropsWeapons.Pools.Launchers.Pool_Undertaker", HintPrefix.LEGENDARY, HintSuffix.LAUNCHER, "Undertaker"),
    ItemData("DedicatedDropsWeapons.Pools.MP.Pool_Reaper", HintPrefix.LEGENDARY, HintSuffix.PISTOL, "Reaper"),
    ItemData("DedicatedDropsWeapons.Pools.MP.Pool_Stalker", HintPrefix.PEARL, HintSuffix.PISTOL, "Stalker"),
    ItemData("DedicatedDropsWeapons.Pools.MP.Pool_Thanatos", HintPrefix.LEGENDARY, HintSuffix.PISTOL, "Thanatos"),
    ItemData("DedicatedDropsWeapons.Pools.MP.Pool_Vengeance", HintPrefix.LEGENDARY, HintSuffix.PISTOL, "Vengeance"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_ChiquitoAmigo", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Chiquito Amigo"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Firehawk", HintPrefix.LEGENDARY, HintSuffix.PISTOL, "Firehawk"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Gemini", HintPrefix.LEGENDARY, HintSuffix.PISTOL, "Gemini"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Hornet", HintPrefix.LEGENDARY, HintSuffix.PISTOL, "Hornet"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_InvaderPistol", HintPrefix.LEGENDARY, HintSuffix.PISTOL, "Invader (Pistol)"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Nemesis", HintPrefix.LEGENDARY, HintSuffix.PISTOL, "Nemesis"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Nemesis_Invader", HintPrefix.HYBRID, HintSuffix.WEAPON, "Nemesis/Invader"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Protector", HintPrefix.LEGENDARY, HintSuffix.PISTOL, "Protector"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Protector_ChiquitoAmigo", HintPrefix.HYBRID, HintSuffix.WEAPON, "Chiquito Amigo/Protector"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Rebel", HintPrefix.LEGENDARY, HintSuffix.PISTOL, "Rebel"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_TheDove", HintPrefix.UNIQUE, HintSuffix.WEAPON, "The Dove"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Troll", HintPrefix.LEGENDARY, HintSuffix.PISTOL, "Troll"),
    ItemData("DedicatedDropsWeapons.Pools.Repeaters.Pool_Violator", HintPrefix.LEGENDARY, HintSuffix.PISTOL, "Violator"),
    ItemData("DedicatedDropsWeapons.Pools.Revolver.Pool_Anaconda", HintPrefix.LEGENDARY, HintSuffix.PISTOL, "Anaconda"),
    ItemData("DedicatedDropsWeapons.Pools.Revolver.Pool_Aries", HintPrefix.PEARL, HintSuffix.PISTOL, "Aries"),
    ItemData("DedicatedDropsWeapons.Pools.Revolver.Pool_Chimera", HintPrefix.LEGENDARY, HintSuffix.PISTOL, "Chimera"),
    ItemData("DedicatedDropsWeapons.Pools.Revolver.Pool_Defiler", HintPrefix.LEGENDARY, HintSuffix.PISTOL, "Defiler"),
    ItemData("DedicatedDropsWeapons.Pools.Revolver.Pool_Equalizer", HintPrefix.LEGENDARY, HintSuffix.PISTOL, "Equalizer"),
    ItemData("DedicatedDropsWeapons.Pools.Revolver.Pool_Unforgiven", HintPrefix.LEGENDARY, HintSuffix.PISTOL, "Unforgiven"),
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
    ItemData("DedicatedDropsRando.Shields.ItemPool.Unique.KingWeeWee_Shield", HintPrefix.UNIQUE, HintSuffix.ITEM, "Wee Wee's Super Booster"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Unique.Weapons_Unique_Knox", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Knoxx's Gold"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Unique.Weapons_Unique_Kyros", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Kyro's Power"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Unique.Weapons_Unique_Typhon", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Typhoon"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Unique.Weapons_BaronFlynt", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Boomstick"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Unique.Weapons_BoneHead", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Bone Shredder"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Unique.Weapons_JaynisKobb", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Meat Grinder"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Unique.Weapons_Krom", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Krom's Sidearm"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Unique.Weapons_MasterMcCloud", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Cannon"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Unique.Weapons_NineToes", HintPrefix.UNIQUE, HintSuffix.WEAPON, "The Clipper"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Unique.Weapons_OneEyedJack", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Madjack"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Unique.Weapons_Reaver", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Reaver's Edge"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Unique.Weapons_Sledge", HintPrefix.UNIQUE, HintSuffix.WEAPON, "Sledge's Shotgun"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Unique.Weapons_TaylorKobb", HintPrefix.UNIQUE, HintSuffix.WEAPON, "The Roaster"),

    ItemData("DedicatedDropsRando.Weapons.Pools.AShotgun.Pool_AShotgun_Hyperion", HintPrefix.COMMON, HintSuffix.SHOTGUN, "Hyperion Assault Shotgun"),
    ItemData("DedicatedDropsRando.Weapons.Pools.AShotgun.Pool_AShotgun_Maliwan", HintPrefix.COMMON, HintSuffix.SHOTGUN, "Maliwan Assault Shotgun"),
    ItemData("DedicatedDropsRando.Weapons.Pools.AShotgun.Pool_AShotgun_SnS", HintPrefix.COMMON, HintSuffix.SHOTGUN, "S&S Assault Shotgun"),
    ItemData("DedicatedDropsRando.Weapons.Pools.AShotgun.Pool_AShotgun_Vladof", HintPrefix.COMMON, HintSuffix.SHOTGUN, "Vladof Assault Shotgun"),
    ItemData("DedicatedDropsRando.Weapons.Pools.ASniper.Pool_ASniper_Dahl", HintPrefix.COMMON, HintSuffix.SNIPER, "Dahl Semi Auto Sniper"),
    ItemData("DedicatedDropsRando.Weapons.Pools.ASniper.Pool_ASniper_Hyperion", HintPrefix.COMMON, HintSuffix.SNIPER, "Hyperion Semi Auto Sniper"),
    ItemData("DedicatedDropsRando.Weapons.Pools.ASniper.Pool_ASniper_SnS", HintPrefix.COMMON, HintSuffix.SNIPER, "S&S Semi Auto Sniper"),
    ItemData("DedicatedDropsRando.Weapons.Pools.ASniper.Pool_ASniper_Torgue", HintPrefix.COMMON, HintSuffix.SNIPER, "Torgue Semi Auto Sniper"),
    ItemData("DedicatedDropsRando.Weapons.Pools.BSniper.Pool_BSniper_Atlas", HintPrefix.COMMON, HintSuffix.SNIPER, "Atlas Bolt Sniper"),
    ItemData("DedicatedDropsRando.Weapons.Pools.BSniper.Pool_BSniper_Jakobs", HintPrefix.COMMON, HintSuffix.SNIPER, "Jakobs Bolt Sniper"),
    ItemData("DedicatedDropsRando.Weapons.Pools.BSniper.Pool_BSniper_Maliwan", HintPrefix.COMMON, HintSuffix.SNIPER, "Maliwan Bolt Sniper"),
    ItemData("DedicatedDropsRando.Weapons.Pools.BSniper.Pool_BSniper_Vladof", HintPrefix.COMMON, HintSuffix.SNIPER, "Vladof Bolt Sniper"),
    ItemData("DedicatedDropsRando.Weapons.Pools.BSniper.Pool_BSniper_Gearbox", HintPrefix.COMMON, HintSuffix.SNIPER, "Gearbox Bolt Sniper"),
    ItemData("DedicatedDropsRando.Weapons.Pools.CRifle.Pool_CRifle_Dahl", HintPrefix.COMMON, HintSuffix.ASSAULTRIFLE, "Dahl Combat Rifle"),
    ItemData("DedicatedDropsRando.Weapons.Pools.CRifle.Pool_CRifle_Hyperion", HintPrefix.COMMON, HintSuffix.ASSAULTRIFLE, "Hyperion Combat Rifle"),
    ItemData("DedicatedDropsRando.Weapons.Pools.CRifle.Pool_CRifle_Tediore", HintPrefix.COMMON, HintSuffix.ASSAULTRIFLE, "Tediore Combat Rifle"),
    ItemData("DedicatedDropsRando.Weapons.Pools.CRifle.Pool_CRifle_Gearbox", HintPrefix.COMMON, HintSuffix.ASSAULTRIFLE, "Gearbox Combat Rifle"),
    ItemData("DedicatedDropsRando.Weapons.Pools.CShotgun.Pool_CShotgun_Atlas", HintPrefix.COMMON, HintSuffix.SHOTGUN, "Atlas Shotgun"),
    ItemData("DedicatedDropsRando.Weapons.Pools.CShotgun.Pool_CShotgun_Dahl", HintPrefix.COMMON, HintSuffix.SHOTGUN, "Dahl Shotgun"),
    ItemData("DedicatedDropsRando.Weapons.Pools.CShotgun.Pool_CShotgun_Jakobs", HintPrefix.COMMON, HintSuffix.SHOTGUN, "Jakobs Shotgun"),
    ItemData("DedicatedDropsRando.Weapons.Pools.CShotgun.Pool_CShotgun_Tediore", HintPrefix.COMMON, HintSuffix.SHOTGUN, "Tediore Shotgun"),
    ItemData("DedicatedDropsRando.Weapons.Pools.CShotgun.Pool_CShotgun_Torgue", HintPrefix.COMMON, HintSuffix.SHOTGUN, "Torgue Shotgun"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Launcher.Pool_Launcher_Hyperion", HintPrefix.COMMON, HintSuffix.LAUNCHER, "Hyperion Launcher"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Launcher.Pool_Launcher_Maliwan", HintPrefix.COMMON, HintSuffix.LAUNCHER, "Maliwan Launcher"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Launcher.Pool_Launcher_Torgue", HintPrefix.COMMON, HintSuffix.LAUNCHER, "Torgue Launcher"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Launcher.Pool_Launcher_Vladof", HintPrefix.COMMON, HintSuffix.LAUNCHER, "Vladof Launcher"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Launcher.Pool_Launcher_Gearbox", HintPrefix.COMMON, HintSuffix.LAUNCHER, "Gearbox Launcher"),
    ItemData("DedicatedDropsRando.Weapons.Pools.MG.Pool_MG_Atlas", HintPrefix.COMMON, HintSuffix.ASSAULTRIFLE, "Atlas Support MG"),
    ItemData("DedicatedDropsRando.Weapons.Pools.MG.Pool_MG_SnS", HintPrefix.COMMON, HintSuffix.ASSAULTRIFLE, "S&S Support MG"),
    ItemData("DedicatedDropsRando.Weapons.Pools.MG.Pool_MG_Torgue", HintPrefix.COMMON, HintSuffix.ASSAULTRIFLE, "Torgue Support MG"),
    ItemData("DedicatedDropsRando.Weapons.Pools.MG.Pool_MG_Vladof", HintPrefix.COMMON, HintSuffix.ASSAULTRIFLE, "Vladof Support MG"),
    ItemData("DedicatedDropsRando.Weapons.Pools.MP.Pool_MP_Hyperion", HintPrefix.COMMON, HintSuffix.PISTOL, "Hyperion Machine Pistol"),
    ItemData("DedicatedDropsRando.Weapons.Pools.MP.Pool_MP_SnS", HintPrefix.COMMON, HintSuffix.PISTOL, "S&S Machine Pistol"),
    ItemData("DedicatedDropsRando.Weapons.Pools.MP.Pool_MP_Vladof", HintPrefix.COMMON, HintSuffix.PISTOL, "Vladof Machine Pistol"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Repeater.Pool_Repeater_Atlas", HintPrefix.COMMON, HintSuffix.PISTOL, "Atlas Repeater"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Repeater.Pool_Repeater_Dahl", HintPrefix.COMMON, HintSuffix.PISTOL, "Dahl Repeater"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Repeater.Pool_Repeater_Hyperion", HintPrefix.COMMON, HintSuffix.PISTOL, "Hyperion Repeater"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Repeater.Pool_Repeater_Maliwan", HintPrefix.COMMON, HintSuffix.PISTOL, "Maliwan Repeater"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Repeater.Pool_Repeater_Sns", HintPrefix.COMMON, HintSuffix.PISTOL, "S&S Repeater"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Repeater.Pool_Repeater_Tediore", HintPrefix.COMMON, HintSuffix.PISTOL, "Tediore Repeater"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Repeater.Pool_Repeater_Torgue", HintPrefix.COMMON, HintSuffix.PISTOL, "Torgue Repeater"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Repeater.Pool_Repeater_Gearbox", HintPrefix.COMMON, HintSuffix.PISTOL, "Gearbox Repeater"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Revolver.Pool_Revolver_Atlas", HintPrefix.COMMON, HintSuffix.PISTOL, "Atlas Revolver"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Revolver.Pool_Revolver_Dahl", HintPrefix.COMMON, HintSuffix.PISTOL, "Dahl Revolver"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Revolver.Pool_Revolver_Jakobs", HintPrefix.COMMON, HintSuffix.PISTOL, "Jakobs Revolver"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Revolver.Pool_Revolver_Maliwan", HintPrefix.COMMON, HintSuffix.PISTOL, "Maliwan Revolver"),
    ItemData("DedicatedDropsRando.Weapons.Pools.Revolver.Pool_Revolver_Tediore", HintPrefix.COMMON, HintSuffix.PISTOL, "Tediore Revolver"),
    ItemData("DedicatedDropsRando.Weapons.Pools.SMG.Pool_SMG_Dahl", HintPrefix.COMMON, HintSuffix.SMG, "Dahl SMG"),
    ItemData("DedicatedDropsRando.Weapons.Pools.SMG.Pool_SMG_Hyperion", HintPrefix.COMMON, HintSuffix.SMG, "Hyperion SMG"),
    ItemData("DedicatedDropsRando.Weapons.Pools.SMG.Pool_SMG_Maliwan", HintPrefix.COMMON, HintSuffix.SMG, "Maliwan SMG"),
    ItemData("DedicatedDropsRando.Weapons.Pools.SMG.Pool_SMG_Tediore", HintPrefix.COMMON, HintSuffix.SMG, "Tediore SMG"),
    ItemData("DedicatedDropsRando.Weapons.Pools.SMG.Pool_SMG_Torgue", HintPrefix.COMMON, HintSuffix.SMG, "Torgue SMG"),
    ItemData("DedicatedDropsRando.Weapons.Pools.SMG.Pool_SMG_Gearbox", HintPrefix.COMMON, HintSuffix.SMG, "Gearbox SMG"),
    ItemData("DedicatedDropsRando.Shields.ItemPool.Pool_Shield_Anshin", HintPrefix.COMMON, HintSuffix.SHIELD, "Anshin Shield"),
    ItemData("DedicatedDropsRando.Shields.ItemPool.Pool_Shield_Atlas", HintPrefix.COMMON, HintSuffix.SHIELD, "Atlas Atlas"),
    ItemData("DedicatedDropsRando.Shields.ItemPool.Pool_Shield_Dahl", HintPrefix.COMMON, HintSuffix.SHIELD, "Dahl Shield"),
    ItemData("DedicatedDropsRando.Shields.ItemPool.Pool_Shield_Hyperion", HintPrefix.COMMON, HintSuffix.SHIELD, "Hyperion Shield"),
    ItemData("DedicatedDropsRando.Shields.ItemPool.Pool_Shield_Maliwan", HintPrefix.COMMON, HintSuffix.SHIELD, "Maliwan Shield"),
    ItemData("DedicatedDropsRando.Shields.ItemPool.Pool_Shield_Pangolin", HintPrefix.COMMON, HintSuffix.SHIELD, "Pangolin Shield"),
    ItemData("DedicatedDropsRando.Shields.ItemPool.Pool_Shield_SnS", HintPrefix.COMMON, HintSuffix.SHIELD, "S&S Shield"),
    ItemData("DedicatedDropsRando.Shields.ItemPool.Pool_Shield_Tediore", HintPrefix.COMMON, HintSuffix.SHIELD, "Tediore Shield"),
    ItemData("DedicatedDropsRando.Shields.ItemPool.Pool_Shield_Torgue", HintPrefix.COMMON, HintSuffix.SHIELD, "Torgue Shield"),
    ItemData("DedicatedDropsRando.Shields.ItemPool.Pool_Shield_Vladof", HintPrefix.COMMON, HintSuffix.SHIELD, "Vladof Shield"),

]




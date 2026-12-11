from mods_base import get_pc, SliderOption, BoolOption
from unrealsdk import find_object,find_class,load_package,make_struct,construct_object
from unrealsdk.unreal import UObject 
from random import randint, Random
import time

from .randomizer import get_new_drop, get_randomizer_value, get_loot_rando, get_randomizer_dict, update_tracker
from .items import format_hint
from .locations import get_location,Location

oidALSlider = SliderOption(
    "Loot Scale Mult",
    4,
    0.1,
    10,
    0.1,
    description="Item part quality scales with your player level. If you don't like the quality of your drops at your current level, lower this for worse parts or increase it for better parts.\nThe option slider only shows values that end in 0.5 increments so youll have to count. :)"
)

oidHintType = BoolOption(
    "Hint Type",
    False,
    "Spoiler",
    "Vague",
    description="Controls what shows on the hints.\n Vague will be a description of the item, Spoiler will be the items name."
)

VERY_LOW:int = 2
LOW:int = 10
MEDIUM_LOW:int = 15
MEDIUM:int = 20
COMMON:int = 33

RANDOM_LEGENDARY:int = 8
MOB_FARM:int = 3
BADASS_MOB_FARM:int = 7


#VERY_LOW:int =100
#LOW:int = 100
#MEDIUM_LOW:int = 100
#MEDIUM:int = 100
#COMMON:int = 100
#
#RANDOM_LEGENDARY:int = 100

item_pool_default = find_class('ItemPool').ClassDefaultObject

def spawn_item(pool_def:UObject,pawn:UObject,awesome_level:int) -> UObject:
    _, new_items = item_pool_default.SpawnBalancedInventoryFromPool(
                    pool_def, pawn.GetGameStage(), int(awesome_level), pawn, []
                    )
    return new_items[0]

def spawn_item_underdome(pool_def:UObject,pawn:UObject,awesome_level:int,game_stage:int) -> UObject:
    _, new_items = item_pool_default.SpawnBalancedInventoryFromPool(
                    pool_def, game_stage, int(awesome_level), pawn, []
                    )
    return new_items[0]

rng = Random(time.time())

def roll_for_drop(percent_chance:int) -> bool:
    return rng.randint(1, 100) <= percent_chance


def remove_item(inv_manager:UObject,item_name:str) -> None:
    item_in_inv = inv_manager.InventoryChain
    item_name = item_name.lower()
    while item_in_inv:
        #print(f"item>> {item_in_inv.GetHumanReadableName().lower()}")
        if item_name in item_in_inv.GetHumanReadableName().lower():
            inv_manager.RemoveFromInventory(item_in_inv)
            break
        item_in_inv = item_in_inv.Inventory
    return


locational_drops = {
    'gd_VaultBoss_Main.population.Pawn_Balance_VaultBoss_Main': 
    make_struct('Vector',X=-12839,Y=6023,Z=11095),

    'gd_Balance_Enemies_Creatures.Rakk.Pawn_Balance_Rakk_Mothrakk': 
    make_struct('Vector',X=-35821, Y=-19287, Z=234),

    'dlc4_gd_Balance_Enemies.MINAC.Pawn_Balance_MINAC_EyeTurret': 
    make_struct('Vector',X=-4009, Y=48055, Z=257),

    'dlc4_gd_Balance_Enemies.ClapTrap.Named.Pawn_Balance_INAC': 
    make_struct('Vector',X=-4009, Y=48055, Z=257),
}

no_vel = make_struct('Vector')

class Enemy:
    registry = {}
    pawn: UObject
    items_to_drop: list[str] = []
    hints:list[str] = []
    balance_state:str
    pawn_name:str
    drop_chance:int
    mob_farm:bool = False
    num_drops:int = 1
    underdome_cloned:str = ""

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        Enemy.registry[cls.balance_state] = cls
    
    def __init__(self) -> None:
        self.pawn: UObject
        self.items_to_drop: list[str] = []
        self.hints:list[str] = []
        self.balance_state:str
        self.pawn_name:str

    def on_enemy_death(self):
        load_package('DedicatedDropsWeapons')
        load_package('DedicatedDropsGear')
        load_package('DedicatedDropsPools')
        load_package('DedicatedDropsRando')

        if get_randomizer_value() and get_loot_rando():
            self.do_loot_rando_drop()
            return
        
        if len(self.items_to_drop):
            awesome_level = int(get_pc().Pawn.GetExpLevel() * oidALSlider.value)
            for item in self.items_to_drop:
                item_to_drop = get_new_drop(self.balance_state, item)
                pool_def = find_object('ItemPoolDefinition', item_to_drop)
                spawned_item = spawn_item(pool_def, self.pawn, awesome_level)
                if self.balance_state not in locational_drops.keys():
                    spawned_item.GiveTo(self.pawn, False)
                else:
                    spawned_item.DropFrom(locational_drops[self.balance_state], no_vel)


    def do_loot_rando_drop(self):
        randomizer_dict = get_randomizer_dict()
        
        if self.underdome_cloned != "":
            drop_balance_path = self.underdome_cloned
        else:
            drop_balance_path = self.balance_state

        dropped = False
        for i in range(self.num_drops):
            if randomizer_dict[drop_balance_path] == "Nothing":
                pool_def = find_object('ItemPoolDefinition', 'DedicatedDropsRando.Dud.DudPool')
                pool_def.BalancedItems[0].InvBalanceDefinition.InventoryDefinition.bAutomaticallyPickup = False
                dropped = True
            else:
                if roll_for_drop(self.drop_chance):
                    path = randomizer_dict[drop_balance_path].item_path
                    load_package(path)
                    pool_def = find_object("ItemPoolDefinition", path)
                    dropped = True
                else:
                    vanilla_pool_def = find_object("ItemPoolDefinition", 'DedicatedDropsRando.Hint.HintPool')
                    inv_bal = find_object("InventoryBalanceDefinition", 'DedicatedDropsRando.Hint.HintBalanceDef')
                    item_def = find_object("ItemDefinition", 'DedicatedDropsRando.Hint.hint_def')
                    new_pool = construct_object(vanilla_pool_def.Class, self.pawn, template_obj=vanilla_pool_def)
                    new_inv_bal = construct_object(inv_bal.Class, self.pawn, template_obj=inv_bal)
                    new_item_def = construct_object(item_def.Class, self.pawn, template_obj=item_def)
                    new_pool.BalancedItems[0].InvBalanceDefinition = new_inv_bal
                    new_inv_bal.InventoryDefinition = new_item_def
                    new_item_def.ItemName = self.pawn_name
                    new_item = randomizer_dict[drop_balance_path]
                    if oidHintType.value:
                        hint_desc:str = randomizer_dict[drop_balance_path].item_name
                        if "S&S" in hint_desc:
                            hint_desc = hint_desc.replace("S&S", "S&amp;S")
                    else:
                        hint_desc = format_hint(new_item.hint_prefix, new_item.hint_suffix)
                    new_item_def.CustomPresentations[0].Description = hint_desc
                    new_item_def.CustomPresentations[1].Description = f"Drop chance: {self.drop_chance}%"

                    pool_def = new_pool


            if pool_def:
                awesome_level = int(get_pc().Pawn.GetExpLevel() * oidALSlider.value)
                spawned_item = spawn_item(pool_def, self.pawn, awesome_level)
                if drop_balance_path not in locational_drops.keys():
                    spawned_item.GiveTo(self.pawn, False)
                else:
                    spawned_item.DropFrom(locational_drops[drop_balance_path], no_vel)

        update_tracker(get_location(drop_balance_path), dropped)
        return


class NineToes(Enemy):
    balance_state = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_NineToes'
    pawn_name = '9 Toes'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, 'The Clipper')
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_NineToes')

        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_Troll')
        if roll_for_drop(VERY_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.MP.Pool_Stalker')
        return super().on_enemy_death()

    
class Pinky(Enemy):
    balance_state = 'gd_Balance_Enemies_Creatures.Skags.Pawn_Balance_Skag_Pinky'
    pawn_name = 'Pinky'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Revolver.Pool_Equalizer')
        return super().on_enemy_death()


class Digit(Enemy):
    balance_state = 'gd_Balance_Enemies_Creatures.Skags.Pawn_Balance_Skag_Digit'
    pawn_name = 'Digit'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Revolver.Pool_Anaconda')
        return super().on_enemy_death()
    

class BoneHead(Enemy):
    balance_state = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_Bonehead'
    pawn_name = 'Bone Head'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, 'Bone Shredder')
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_BoneHead')

        if roll_for_drop(VERY_LOW):
            remove_item(self.pawn.InvManager, 'Bone Shredder')
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SMG.Pool_BoneShredder_Savior')

        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SMG.Pool_Savior')
        return super().on_enemy_death()    
    

class RoidRagePsycho(Enemy):
    balance_state = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_RoidRagePsycho'
    pawn_name = 'Roid Rage Psycho'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Launchers.Pool_Redemption')
        if roll_for_drop(VERY_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Launchers.Pool_Undertaker')
        return super().on_enemy_death()
    

class Sledge(Enemy):
    balance_state = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_Sledge'
    pawn_name = 'Sledge'
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, "Sledge's Shotgun")
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_Sledge')

        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.CShotgun.Pool_Striker')
        return super().on_enemy_death()
    

class MadMel(Enemy):
    balance_state = 'gd_CheetahsPaw.VehicleArchetype.Mad_Mel'
    pawn_name = 'Mad Mel'
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Launchers.Pool_Mongol')
        if roll_for_drop(VERY_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.LMG.Pool_Serpens')
        return super().on_enemy_death()


class Krom(Enemy):
    balance_state = 'gd_banditkromboss.Vehicle.Krom_Turret_Archetype'
    pawn_name = 'Krom'
    drop_chance = COMMON
    num_drops = 3

    def on_enemy_death(self):
        if get_randomizer_value():
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_Krom')

        if roll_for_drop(25):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Revolver.Pool_Unforgiven')
        return super().on_enemy_death()


class JaynisKobb(Enemy):
    balance_state = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_Kobb_Jaynis'
    pawn_name = 'Jaynis Kobb'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, 'The Meat Grinder')
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_JaynisKobb')

        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.LMG.Pool_Bastard')
        return super().on_enemy_death()
    

class TaylorKobb(Enemy):
    balance_state = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_Kobb_Taylor'
    pawn_name = 'Taylor Kobb'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, 'The Roaster')
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_TaylorKobb')

        if roll_for_drop(VERY_LOW):
            remove_item(self.pawn.InvManager, 'The Roaster')
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Launchers.Pool_Rhino_TheRoaster')
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Launchers.Pool_Rhino')
        return super().on_enemy_death()    


class RakkHive(Enemy):
    balance_state = 'gd_Balance_Enemies_Creatures.RakkHive.Pawn_Balance_RakkHive'
    pawn_name = "Rakk Hive"
    drop_chance = MEDIUM
    num_drops = 2

    def on_enemy_death(self):
        remove_item(self.pawn.InvManager, 'Leviathan')
        if get_randomizer_value():
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsPools.CustomPools.RakkHive_Leviathan')
        else:
            self.items_to_drop.append('DedicatedDropsPools.CustomPools.RakkHive_Leviathan')

        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Launchers.Pool_Nidhogg')
        if roll_for_drop(VERY_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.CShotgun.Pool_Jackal')
        return super().on_enemy_death()


class Hanz(Enemy):
    balance_state = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_Hanz'
    pawn_name = 'Hanz'
    drop_chance = MEDIUM
    num_drops = 2

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_Violator')
        return super().on_enemy_death()
    

class Franz(Enemy):
    balance_state = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_Franz'
    pawn_name = 'Franz'
    drop_chance = MEDIUM
    num_drops = 2

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SMG.Pool_Gasher')
        return super().on_enemy_death()
    

class BaronFlynt(Enemy):
    balance_state = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_BaronFlynt'
    pawn_name = 'Baron Flynt'
    drop_chance = MEDIUM
    num_drops = 2

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, 'Boom Stick')
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_BaronFlynt')

        if roll_for_drop(VERY_LOW):
            remove_item(self.pawn.InvManager, 'Boom Stick')
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.CShotgun.Pool_FriendlyFire_Boomstick')
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.CShotgun.Pool_FriendlyFire')
        return super().on_enemy_death()
    

class MasterMcCloud(Enemy):
    balance_state = 'gd_Balance_Enemies_Humans.CrimsonLance.Pawn_Balance_MasterMcCloud'
    pawn_name = 'Master McCloud'
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, "Cannon")
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_MasterMcCloud')

        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.ECannon.Pool_MegaCannon')
        return super().on_enemy_death()
    

set_destroyer:bool = False
class Destroyer(Enemy):
    balance_state = 'gd_VaultBoss_Main.population.Pawn_Balance_VaultBoss_Main'
    pawn_name = 'Destroyer'
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.CombatRifle.Pool_Destroyer')
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsPools.Pools.Legendary.Pool_LegendaryEridian')
        if roll_for_drop(VERY_LOW):
            self.items_to_drop.append('DedicatedDropsGear.Shields.Pools.Pool_IronClad')

        global set_destroyer
        if set_destroyer:
            return super().on_enemy_death()
        
        load_package('DedicatedDropsWeapons')
        load_package('DedicatedDropsGear')
        load_package('DedicatedDropsPools')
        destroyer_death = find_object('BodyClassDeathDefinition','gd_VaultBoss_Main.Character.BodyDeath_VaultBoss_Main')
        destroyer_death.ObjectFlags |= 0x4000
        
        destroyer_pools = [
            "DedicatedDropsPools.Pools.DestroyerGear.BossPool_Destroyer_Brick",
            "DedicatedDropsPools.Pools.DestroyerGear.BossPool_Destroyer_BrickShield",
            "DedicatedDropsPools.Pools.DestroyerGear.BossPool_Destroyer_Lilith",
            "DedicatedDropsPools.Pools.DestroyerGear.BossPool_Destroyer_LilithShield",
            "DedicatedDropsPools.Pools.DestroyerGear.BossPool_Destroyer_Mordecai",
            "DedicatedDropsPools.Pools.DestroyerGear.BossPool_Destroyer_MordecaiShield",
            "DedicatedDropsPools.Pools.DestroyerGear.BossPool_Destroyer_Roland",
            "DedicatedDropsPools.Pools.DestroyerGear.BossPool_Destroyer_RolandShield",
        ]

        base_pool = destroyer_death.DeathBehaviors[0].ItemPoolList[0]
        for pool in destroyer_pools:
            new_pool = base_pool
            destroyer_death.DeathBehaviors[0].ItemPoolList.append(new_pool)
            destroyer_death.DeathBehaviors[0].ItemPoolList[-1].ItemPool = find_object('ItemPoolDefinition', pool)

        set_destroyer = True
        return super().on_enemy_death()


class Scar(Enemy):
    balance_state = 'gd_Balance_Enemies_Creatures.Skags.Pawn_Balance_Skag_Scar'
    pawn_name = 'Scar'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        remove_item(self.pawn.InvManager, "T.K's Wave")
        if get_randomizer_value():
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append("DedicatedDropsWeapons.Pools.CShotgun.Pool_TKsWave")
                
            if roll_for_drop(VERY_LOW):
                self.items_to_drop.append('DedicatedDropsWeapons.Pools.CShotgun.Pool_Bulldog_TKsWave')

        else:
            if roll_for_drop(VERY_LOW):
                self.items_to_drop.append('DedicatedDropsWeapons.Pools.CShotgun.Pool_Bulldog_TKsWave')
            else:
                self.items_to_drop.append("DedicatedDropsWeapons.Pools.CShotgun.Pool_TKsWave")

        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.CShotgun.Pool_Bulldog')
        return super().on_enemy_death()
    

class Moe(Enemy):
    balance_state = 'gd_Balance_Enemies_Creatures.Skags.Pawn_Balance_Alpha_Moe'
    pawn_name = 'Moe'
    drop_chance = MEDIUM

    def on_enemy_death(self):
        remove_item(self.pawn.InvManager, 'Lady Finger')
        if get_randomizer_value():
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsPools.CustomPools.Moe_LadiesFinger')
        else:
            self.items_to_drop.append('DedicatedDropsPools.CustomPools.Moe_LadiesFinger')
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.BoltSniper.Pool_Volcano')
        return super().on_enemy_death()    
    

class Marley(Enemy):
    balance_state = 'gd_Balance_Enemies_Creatures.Skags.Pawn_Balance_Alpha_Marley'
    pawn_name = 'Marley'
    drop_chance = MEDIUM

    def on_enemy_death(self):
        remove_item(self.pawn.InvManager, 'Rider')
        if get_randomizer_value():
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsPools.CustomPools.SecretChest_Sniper_Rider')
        else:
            self.items_to_drop.append('DedicatedDropsPools.CustomPools.SecretChest_Sniper_Rider')

        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SemiSniper.Pool_Orion')
        return super().on_enemy_death()
    

class Skagzilla(Enemy):
    balance_state = 'gd_Balance_Enemies_Creatures.Skags.Pawn_Balance_Alpha_Skagzilla'
    pawn_name = 'Skagzilla'
    drop_chance = MEDIUM
    num_drops = 2

    def on_enemy_death(self):
        remove_item(self.pawn.InvManager, "Whitting's Elephant Gun")
        if get_randomizer_value():
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsPools.CustomPools.SkagZilla_ElephantGun')
        else:
            self.items_to_drop.append('DedicatedDropsPools.CustomPools.SkagZilla_ElephantGun')

        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.BoltSniper.Pool_Skullmasher')
        if roll_for_drop(VERY_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.BoltSniper.Pool_Bessie')
        return super().on_enemy_death()
    

class Mothrakk(Enemy):
    balance_state = 'gd_Balance_Enemies_Creatures.Rakk.Pawn_Balance_Rakk_Mothrakk'
    pawn_name = 'Mothrakk'
    drop_chance = MEDIUM
    num_drops = 2

    def on_enemy_death(self):
        remove_item(self.pawn.InvManager, 'The Blister')
        if get_randomizer_value():
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsPools.CustomPools.MothRakk_Blister')
        else:
            self.items_to_drop.append('DedicatedDropsPools.CustomPools.MothRakk_Blister')

        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.AShotgun.Pool_CruxCorro')
        return super().on_enemy_death()
    

class KingWeeWee(Enemy):
    balance_state = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_KingWeeWee'
    pawn_name = 'King Wee Wee'
    drop_chance = MEDIUM

    def on_enemy_death(self):
        remove_item(self.pawn.InvManager, 'The Spy')
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, "Wee Wee's Super Booster")
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsPools.CustomPools.KingWeeWee_TheSpy')
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Shields.ItemPool.Unique.KingWeeWee_Shield')
        else:
            self.items_to_drop.append('DedicatedDropsPools.CustomPools.KingWeeWee_TheSpy')

        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SMG.Pool_Bitch')        
        if roll_for_drop(VERY_LOW):
            self.items_to_drop.append('DedicatedDropsGear.Shields.Pools.Pool_Rose')
        return super().on_enemy_death()    


class Reaver(Enemy):
    balance_state = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_Reaver'
    pawn_name = 'Reaver'
    drop_chance = COMMON
    num_drops = 2

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, "Reaver's Edge")
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_Reaver')

        if roll_for_drop(VERY_LOW):
            remove_item(self.pawn.InvManager, "Reaver's Edge")
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SemiSniper.Pool_Penetrator_ReaversEdge')
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SemiSniper.Pool_Penetrator')
        return super().on_enemy_death()


class Slither(Enemy):
    balance_state = 'gd_Balance_Enemies_Creatures.Scythids.Pawn_Balance_Scythid_Slither'
    pawn_name = 'Slither'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        remove_item(self.pawn.InvManager, "The Dove")
        if get_randomizer_value():
            if roll_for_drop(VERY_LOW):
                self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_Hornet_TheDove')
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_TheDove')

        else:
            if roll_for_drop(VERY_LOW):
                self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_Hornet_TheDove')
            else:
                self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_TheDove')

        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_Hornet')
        return super().on_enemy_death()


class Rakkinishu(Enemy):
    balance_state = 'gd_Balance_Enemies_Creatures.Rakk.Pawn_Balance_Rakk_Rakkinishu'
    pawn_name = 'Rakkinishu'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        remove_item(self.pawn.InvManager, "The Sentinel")
        if get_randomizer_value():
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsPools.CustomPools.Rakkinishu_TheSentinel')
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Shields.ItemPool.Pool_CrackedSash')
        else:
            self.items_to_drop.append('DedicatedDropsRando.Shields.ItemPool.Pool_CrackedSash')
            self.items_to_drop.append('DedicatedDropsPools.CustomPools.Rakkinishu_TheSentinel')
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.LMG.Pool_Draco')
        return super().on_enemy_death()
        

class OneEyedJack(Enemy):
    balance_state = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_OneEyeJack'
    pawn_name = "One Eye'd Jack"
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, "Madjack")
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_OneEyedJack')

        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Revolver.Pool_Defiler')
        return super().on_enemy_death()
            

class Helob(Enemy):
    balance_state = 'gd_Balance_Enemies_Creatures.Spiderants.Pawn_Balance_Spiderant_Helob'
    pawn_name = 'Helob'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SemiSniper.Pool_InvaderSniper')
        return super().on_enemy_death()
    

class Widowmaker(Enemy):
    balance_state = 'gd_Balance_Enemies_Creatures.Spiderants.Pawn_Balance_Spiderant_Widowmaker'
    pawn_name = 'Widowmaker'
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SemiSniper.Pool_Cobra')
        return super().on_enemy_death()    
    

class Skrappy(Enemy):
    balance_state = 'gd_Balance_Enemies_Creatures.Skags.Pawn_Balance_Skag_Skrappygrownup'
    pawn_name = 'Skrappy'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.CShotgun.Pool_Bulldog')
        return super().on_enemy_death()
    

class Bleeder(Enemy):
    balance_state = 'gd_Balance_Enemies_Creatures.Scythids.Pawn_Balance_Scythid_Bleeder'
    pawn_name = 'Bleeder'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        remove_item(self.pawn.InvManager, "Nailer")
        if get_randomizer_value():
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsPools.CustomPools.Bleeder_Nailer')
        else:
            self.items_to_drop.append('DedicatedDropsPools.CustomPools.Bleeder_Nailer')
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.BoltSniper.Pool_Surkov')
        return super().on_enemy_death()
    

class KingAracobb(Enemy):
    balance_state = 'gd_Balance_Enemies_Creatures.Spiderants.Pawn_Balance_Spiderant_KingAracobb'
    pawn_name = 'King Aracobb'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_Rebel')
        return super().on_enemy_death()


class QueenTarantella(Enemy):
    balance_state = 'gd_Balance_Enemies_Creatures.Spiderants.Pawn_Balance_Spiderant_QueenTarantella'
    pawn_name = 'Queen Tarantella'
    drop_chance = COMMON

    def on_enemy_death(self):
        remove_item(self.pawn.InvManager, "Patton")
        if get_randomizer_value():
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsPools.CustomPools.Queen_Patton')
        else:
            self.items_to_drop.append('DedicatedDropsPools.CustomPools.Queen_Patton')
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Revolver.Pool_Chimera')
        return super().on_enemy_death()    


class HankReiss(Enemy):
    balance_state = 'dlc1_gd_balance_enemies.WereSkag.Pawn_Balance_HankReiss'
    pawn_name = 'Hank Reiss'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_Firehawk')
        return super().on_enemy_death()


class DrNed(Enemy):
    balance_state = 'dlc1_gd_balance_enemies.Ned.Pawn_Balance_NedEnemy'
    pawn_name = 'Dr. Ned'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SMG.Pool_Wildcat')
        return super().on_enemy_death()
    

class UndeadNed(Enemy):
    balance_state = 'dlc1_gd_balance_enemies.Ned.Pawn_Balance_UndeadNed'
    pawn_name = 'Undead Ned'
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Revolver.Pool_Defiler')
        return super().on_enemy_death()
        

class PumpkinHead(Enemy):
    balance_state = 'dlc1_gd_balance_enemies.Golem.Pawn_Balance_Pumpkinhead'
    pawn_name = 'Pumpkin Head'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SMG.Pool_Hellfire')
        return super().on_enemy_death()
            

class WhiskeyWesley(Enemy):
    balance_state = 'dlc1_gd_balance_enemies.WereSkag.Pawn_Balance_WhiskeyWesley'
    pawn_name = 'Whiskey Wesley'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        com_chance = randint(1,100)
        if com_chance >= 66:
            self.items_to_drop.append('DedicatedDropsGear.Coms.Pools.Loyalty.Roland.Pool_Atlas_Champion')
        elif com_chance >= 33:
            self.items_to_drop.append('DedicatedDropsGear.Coms.Pools.Loyalty.Roland.Pool_SnS_Gunman')
        else:
            self.items_to_drop.append('DedicatedDropsGear.Coms.Pools.Loyalty.Roland.Pool_Vladoff_Patriot')
        return super().on_enemy_death()
    

class Bigfoot(Enemy):
    balance_state = 'dlc1_gd_balance_enemies.WereSkag.Pawn_Balance_BigFoot'
    pawn_name = 'Bigfoot'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        com_chance = randint(1,100)
        if com_chance >= 66:
            self.items_to_drop.append('DedicatedDropsGear.Coms.Pools.Loyalty.Mordecai.Pool_Anshin_PeaceKeeper')
        elif com_chance >= 33:
            self.items_to_drop.append('DedicatedDropsGear.Coms.Pools.Loyalty.Mordecai.Pool_Hyperion_Sharpshooter')
        else:
            self.items_to_drop.append('DedicatedDropsGear.Coms.Pools.Loyalty.Mordecai.Pool_Jakobs_Gunfighter')
        return super().on_enemy_death()    
    

class Redjack(Enemy):
    balance_state = 'dlc1_gd_balance_enemies.WereSkag.Pawn_Balance_RedJack'
    pawn_name = 'Redjack'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        com_chance = randint(1,100)
        if com_chance >= 66:
            self.items_to_drop.append('DedicatedDropsGear.Coms.Pools.Loyalty.Lilith.Pool_Dahl_Professional')
        elif com_chance >= 33:
            self.items_to_drop.append('DedicatedDropsGear.Coms.Pools.Loyalty.Lilith.Pool_Eridian_Warrior')
        else:
            self.items_to_drop.append('DedicatedDropsGear.Coms.Pools.Loyalty.Lilith.Pool_Maliwan_Specialist')
        return super().on_enemy_death()
        

class JackieOCallahan(Enemy):
    balance_state = 'dlc1_gd_balance_enemies.WereSkag.Pawn_Balance_FatherOCallahan'
    pawn_name = "Jackie O'Callahan"
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        com_chance = randint(1,100)
        if com_chance >= 66:
            self.items_to_drop.append('DedicatedDropsGear.Coms.Pools.Loyalty.Brick.Pool_CommonMan_Tediore')
        elif com_chance >= 33:
            self.items_to_drop.append('DedicatedDropsGear.Coms.Pools.Loyalty.Brick.Pool_Pangolin_Tank')
        else:
            self.items_to_drop.append('DedicatedDropsGear.Coms.Pools.Loyalty.Brick.Pool_Torgue_Badass')
        return super().on_enemy_death()
    

class FrankenBill(Enemy):
    balance_state = 'dlc1_gd_balance_enemies.Franken.Pawn_Balance_FrankenBill'
    pawn_name = 'Franken Bill'
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SemiSniper.Pool_Orion')
        if roll_for_drop(VERY_LOW):
            self.items_to_drop.append('DedicatedDropsGear.Shields.Pools.Pool_Omega')
        return super().on_enemy_death()    


class Vulcana(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.CrimsonLance.Named.Pawn_Balance_CLAssassinNamed1'
    pawn_name = 'Vulcana'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if get_randomizer_value():
            if roll_for_drop(VERY_LOW):
                self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_Protector_ChiquitoAmigo')

            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_ChiquitoAmigo')

        else:
            if roll_for_drop(VERY_LOW):
                self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_Protector_ChiquitoAmigo')
            else:
                self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_ChiquitoAmigo')

        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_Protector')
        return super().on_enemy_death()
    

class MrShank(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.Prisoners.Named.Pawn_Balance_Shank'
    pawn_name = 'Mr. Shank'
    drop_chance = COMMON
    num_drops = 2

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.MP.Pool_Reaper')
        return super().on_enemy_death()       


class Knoxx(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.CrimsonLance.Named.Pawn_Balance_Knoxx'
    pawn_name = 'General Knoxx'
    drop_chance = MEDIUM
    num_drops = 2

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, "Knoxx's Gold")
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_Unique_Knox')

        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_InvaderPistol')

        if roll_for_drop(VERY_LOW):
            hybrid_chance = randint(1,100)
            if hybrid_chance >= 25:
                self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_Nemesis')
            else:
                self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_Nemesis_Invader')
        return super().on_enemy_death()    
   

class Hera(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.CrimsonLance.Named.Pawn_Balance_CLAssassinNamed2'
    pawn_name = 'Hera'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if get_randomizer_value():
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsPools.CustomPools.Hera_AthenasWisdom')
        else:
            self.items_to_drop.append('DedicatedDropsPools.CustomPools.Hera_AthenasWisdom')
        if roll_for_drop(COMMON):
            self.items_to_drop.append('DedicatedDropsGear.Coms.Pools.NonLoyalty.Pool_Spectre')
        return super().on_enemy_death()
    

class Minerva(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.CrimsonLance.Named.Pawn_Balance_CLAssassinNamed3'
    pawn_name = 'Minerva'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(COMMON):
            self.items_to_drop.append('DedicatedDropsGear.Coms.Pools.NonLoyalty.Pool_Orge')
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.ERifle.Pool_Firebomb')
        return super().on_enemy_death()    
    

class Chaz(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.Prisoners.Named.Pawn_Balance_Chaz'
    pawn_name = 'Chaz'
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, 'Bone Shredder')
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_BoneHead')
                
        if roll_for_drop(VERY_LOW):
            remove_item(self.pawn.InvManager, 'Bone Shredder')
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SMG.Pool_BoneShredder_Savior')

        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SMG.Pool_Savior')
        return super().on_enemy_death()    
    

class Kyros(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.CrimsonLance.Named.Pawn_Balance_Kyros'
    pawn_name = 'Kyros'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, "Kyros' Power")
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_Unique_Kyros')

        if roll_for_drop(VERY_LOW):
            remove_item(self.pawn.InvManager, "Kyros' Power")
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.BoltSniper.Pool_Cyclops_KyrosPower')
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.BoltSniper.Pool_Cyclops')
        return super().on_enemy_death()    
    

class Typhon(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.CrimsonLance.Named.Pawn_Balance_Typhon'
    pawn_name = 'Typhon'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, 'Typhoon')
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_Unique_Typhon')

        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.MP.Pool_Vengeance')
        if roll_for_drop(VERY_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SMG.Pool_Tsunami')
        return super().on_enemy_death()    
        

class Motorhead(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.Bandits.Named.Pawn_Balance_MotorHead'
    pawn_name = 'Motorhead'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsPools.CustomPools.Weapons_Unique_MotorHead')
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.AShotgun.Pool_Hammer')
        return super().on_enemy_death()    
            

class Skyscraper(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.Drifters.Named.Pawn_Balance_Named1'
    pawn_name = 'Skyscraper'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.ERifle.Pool_SplatterGun')
        return super().on_enemy_death()    
    

class Ajax(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.CrimsonLance.Named.Pawn_Balance_Ajax'
    pawn_name = 'Ajax'
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, "Ajax's Spear")
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('dlc3_gd_itempools.CrimsonLance.Weapons_Unique_Ajax')

        if roll_for_drop(VERY_LOW):
            remove_item(self.pawn.InvManager, "Ajax's Spear")
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.LMG.Pool_Ogre_AjaxSpear')
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.LMG.Pool_Ogre')
        return super().on_enemy_death()    
        

class Ceresia(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.CrimsonLance.Named.Pawn_Balance_CLAssassinNamed4'
    pawn_name = 'Ceresia'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(COMMON):
            self.items_to_drop.append('DedicatedDropsGear.Coms.Pools.NonLoyalty.Pool_Truxican')
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.CShotgun.Pool_Defender')
        return super().on_enemy_death()    
    

class Helicon(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.CrimsonLance.Named.Pawn_Balance_CLAssassinNamed5'
    pawn_name = 'Helicon'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(COMMON):
            self.items_to_drop.append('DedicatedDropsGear.Coms.Pools.NonLoyalty.Pool_Marine')
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_Troll')
        return super().on_enemy_death()    
        

class SteeleTrap(Enemy):
    balance_state = 'dlc4_gd_Balance_Enemies.SteeleTrap.Pawn_Balance_SteeleTrap'
    pawn_name = 'Steele-Trap (Scorched Snake)'
    drop_chance = MEDIUM
    num_drops = 2

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.MP.Pool_Thanatos')
        return super().on_enemy_death()    
class SteeleTrap2(Enemy):
    balance_state = 'dlc4_gd_Balance_Enemies.SteeleTrap.Pawn_Balance_SteeleTrap2'
    pawn_name = 'Steele-Trap (Wayward Pass)'
    drop_chance = COMMON

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.MP.Pool_Thanatos')
        return super().on_enemy_death()            


class NedTrap(Enemy):
    balance_state = 'dlc4_gd_Balance_Enemies.NedTrap.Pawn_Balance_NedTrap'
    pawn_name = 'Ned-Trap'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.CombatRifle.Pool_Raven')
        if roll_for_drop(VERY_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Revolver.Pool_Aries')
        return super().on_enemy_death()    


class KnoxxTrap(Enemy):
    balance_state = 'dlc4_gd_Balance_Enemies.KnoxxTrap.Pawn_Balance_KnoxxTrap'
    pawn_name = 'Knoxx-Trap (Sanders Gorge)'
    drop_chance = MEDIUM
    num_drops = 3

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_Gemini')
        return super().on_enemy_death()   
class KnoxxTrap2(Enemy):
    balance_state = 'dlc4_gd_Balance_Enemies.KnoxxTrap.Pawn_Balance_KnoxxTrap2'
    pawn_name = 'Knoxx-Trap (Wayward Pass)'
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_Gemini')
        return super().on_enemy_death()     


class UndeadNedTrap(Enemy):
    balance_state = 'dlc4_gd_Balance_Enemies.NedTrap.Pawn_Balance_UndeadNedTrap'
    pawn_name = 'Undead Ned-Trap'
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.AShotgun.Pool_CruxExplo')
        return super().on_enemy_death()    


class MINAC(Enemy):
    balance_state = 'dlc4_gd_Balance_Enemies.MINAC.Pawn_Balance_MINAC_EyeTurret'
    pawn_name = 'MINAC'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Launchers.Pool_Nidhogg')
        return super().on_enemy_death()
    

class INAC(Enemy):
    balance_state = 'dlc4_gd_Balance_Enemies.ClapTrap.Named.Pawn_Balance_INAC'
    pawn_name = 'INAC'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.LMG.Pool_Revolution')
        if roll_for_drop(VERY_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.CombatRifle.Pool_Avenger')
        return super().on_enemy_death()    
    

class SuperBadSoldier(Enemy):
    balance_state = 'dlc4_gd_Balance_Enemies.Hyperion.Named.Pawn_Balance_SuperbadSoldier'
    pawn_name = 'Super Bad Soldier'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.AShotgun.Pool_Butcher')
        return super().on_enemy_death()    


class CluckTrap(Enemy):
    balance_state = 'dlc4_gd_Balance_Enemies.ClapTrap.Named.Pawn_Balance_DLC4_Clucktrap'
    pawn_name = 'Cluck-Trap'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.CombatRifle.Pool_Guardian')
        return super().on_enemy_death()


class DFault(Enemy):
    balance_state = 'dlc4_gd_Balance_Enemies.Bandits.Named.Pawn_Balance_D-Fault'
    pawn_name = 'D-Fault'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.CShotgun.Pool_Hydra')
        return super().on_enemy_death()


class RakkTrapHive(Enemy):
    balance_state = 'dlc4_gd_Balance_Enemies.RakkTrapHive.Pawn_Balance_RakkTrapHive'
    pawn_name = 'Rakk-Trap Hive'
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Launchers.Pool_Mongol')
        return super().on_enemy_death()


class BadassDevastator(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.CrimsonLance.Pawn_Balance_BadassDevastator'
    pawn_name = 'Badass Devastator'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(COMMON):
            self.items_to_drop.append('DedicatedDropsGear.Coms.Pools.NonLoyalty.Pool_Marine')
        return super().on_enemy_death()


class TruxicanWrestler(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.Midgets.Named.Pawn_Balance_TWrestler'
    pawn_name = 'Truxican Wrestler'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(COMMON):
            self.items_to_drop.append('DedicatedDropsGear.Coms.Pools.NonLoyalty.Pool_Truxican')
        if roll_for_drop(RANDOM_LEGENDARY):
            self.items_to_drop.append('DedicatedDropsPools.Pools.Legendary.Pool_Legendary_All')
        return super().on_enemy_death()


class MeatPopsicle(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.Midgets.Named.Pawn_Balance_MeatPop'
    pawn_name = 'Meat Popsicle'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(RANDOM_LEGENDARY):
            self.items_to_drop.append('DedicatedDropsPools.Pools.Legendary.Pool_Legendary_All')
        return super().on_enemy_death()


class MiniSteve(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.Midgets.Named.Pawn_Balance_MiniSteve'
    pawn_name = 'Mini Steve'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(RANDOM_LEGENDARY):
            self.items_to_drop.append('DedicatedDropsPools.Pools.Legendary.Pool_Legendary_All')
        return super().on_enemy_death()


class DumpsterDiver(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.Midgets.Named.Pawn_Balance_DumpsterDiver'
    pawn_name = 'Dumpster Diver'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(RANDOM_LEGENDARY):
            self.items_to_drop.append('DedicatedDropsPools.Pools.Legendary.Pool_Legendary_All')
        return super().on_enemy_death()


class CrimsonShorty(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.Midgets.Named.Pawn_Balance_MidgetLance'
    pawn_name = 'Crimson Shorty'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(RANDOM_LEGENDARY):
            self.items_to_drop.append('DedicatedDropsPools.Pools.Legendary.Pool_Legendary_All')
        return super().on_enemy_death()


class LootGoon(Enemy):
    balance_state = 'dlc1_gd_balance_enemies.Franken.Pawn_Balance_LootGoon'
    pawn_name = 'Loot Goon'
    drop_chance = MEDIUM_LOW
    num_drops = 2

    def on_enemy_death(self):
        if roll_for_drop(LOW):
            self.items_to_drop.append('DedicatedDropsPools.Pools.Legendary.Pool_Legendary_All')
        return super().on_enemy_death()


class BloatedRakk(Enemy):
    balance_state = 'gd_Balance_Enemies_Creatures.Rakk.Pawn_Balance_Rakk_Bloated'
    pawn_name = 'Bloated Rakk'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(3):
            self.items_to_drop.append('DedicatedDropsPools.Pools.Legendary.Pool_Legendary_All')
        return super().on_enemy_death()

    
class BloatedRakkTrap(Enemy):
    balance_state = 'dlc4_gd_Balance_Enemies.Rakk.Pawn_Balance_Rakk-trap_Bloated'
    pawn_name = 'Bloated Rakk-Trap'
    drop_chance = MEDIUM_LOW

    def on_enemy_death(self):
        if roll_for_drop(3):
            self.items_to_drop.append('DedicatedDropsPools.Pools.Legendary.Pool_Legendary_All')
        return super().on_enemy_death()

    
class Crawmerax(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.CrabWorms.Pawn_Balance_Crawmerax'
    pawn_name = 'Crawmerax'
    drop_chance = COMMON
    num_drops = 15

    def on_enemy_death(self):
        return super().on_enemy_death()
    
    
class LanceAssassin(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.CrimsonLance.Pawn_Balance_CLAssassin'
    pawn_name = 'Lance Assassin'
    drop_chance = MOB_FARM
    mob_farm = True

    def on_enemy_death(self):
        return super().on_enemy_death()


class BadassLanceAssassin(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.CrimsonLance.Pawn_Balance_CLAssassinBadass'
    pawn_name = 'Badass Lance Assassin'
    drop_chance = BADASS_MOB_FARM
    mob_farm = True

    def on_enemy_death(self):
        return super().on_enemy_death()


class BadassDesperado(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.Bandits.Pawn_Balance_dlc3_Elite_Badass'
    pawn_name = 'Badass Desperado'
    drop_chance = BADASS_MOB_FARM
    mob_farm = True
    num_drops = 3

    def on_enemy_death(self):
        return super().on_enemy_death()


class BadassBruiser(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.Bandits.Pawn_Balance_dlc3_Heavy_Badass'
    pawn_name = 'Badass Bruiser'
    drop_chance = BADASS_MOB_FARM
    mob_farm = True
    num_drops = 3

    def on_enemy_death(self):
        return super().on_enemy_death()


class DFaultBandit(Enemy):
    balance_state = 'dlc4_gd_Balance_Enemies.Bandits.Common.Pawn_Balance_Grunt_dfault'
    pawn_name = 'DFault Bandit'
    drop_chance = MOB_FARM
    mob_farm = True

    def on_enemy_death(self):
        return super().on_enemy_death()


class DFaultPsycho(Enemy):
    balance_state = 'dlc4_gd_Balance_Enemies.Bandits.Common.Pawn_Balance_Psycho_DFault'
    pawn_name = 'DFault Psycho'
    drop_chance = MOB_FARM
    mob_farm = True

    def on_enemy_death(self):
        return super().on_enemy_death()

    
class BadassPyroTrooper(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.CrimsonLance.Pawn_Balance_CLFireBadass'
    pawn_name = 'Badass Pyro Trooper'
    drop_chance = BADASS_MOB_FARM
    mob_farm = True

    def on_enemy_death(self):
        return super().on_enemy_death()

    
class BadassShockTrooper(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.CrimsonLance.Pawn_Balance_CLShockBadass'
    pawn_name = 'Badass Shock Trooper'
    drop_chance = BADASS_MOB_FARM
    mob_farm = True

    def on_enemy_death(self):
        return super().on_enemy_death()
    
    
class BadassChemicalTrooper(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.CrimsonLance.Pawn_Balance_CLCorrosiveBadass'
    pawn_name = 'Badass Chemical Trooper'
    drop_chance = BADASS_MOB_FARM
    mob_farm = True

    def on_enemy_death(self):
        return super().on_enemy_death()
    
        
class BadassEngineer(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.CrimsonLance.Pawn_Balance_CLEngineerBadass'
    pawn_name = 'Badass Engineer'
    drop_chance = BADASS_MOB_FARM
    mob_farm = True

    def on_enemy_death(self):
        return super().on_enemy_death()
        
        
class BadassDefender(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.CrimsonLance.Pawn_Balance_CLDefenderBadass'
    pawn_name = 'Badass Defender'
    drop_chance = BADASS_MOB_FARM
    mob_farm = True

    def on_enemy_death(self):
        return super().on_enemy_death()
    
    
class BadassRocketeer(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.CrimsonLance.Pawn_Balance_CLBadassRocketeer'
    pawn_name = 'Badass Rocketeer'
    drop_chance = BADASS_MOB_FARM
    mob_farm = True

    def on_enemy_death(self):
        return super().on_enemy_death()


class Drifter(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.Drifters.Pawn_Balance_Drifter'
    pawn_name = 'Drifter'
    drop_chance = MOB_FARM
    mob_farm = True

    def on_enemy_death(self):
        return super().on_enemy_death()


class BadassDrifter(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.Drifters.Pawn_Balance_BadassDrifter'
    pawn_name = 'Badass Drifter'
    drop_chance = BADASS_MOB_FARM
    mob_farm = True
    num_drops = 4

    def on_enemy_death(self):
        return super().on_enemy_death()


class Devastator(Enemy):
    balance_state = 'dlc3_gd_balance_enemies.CrimsonLance.Pawn_Balance_Devastator'
    pawn_name = 'Devastator'
    drop_chance = MOB_FARM
    mob_farm = True

    def on_enemy_death(self):
        return super().on_enemy_death()


class UnderdomeMasterMcCloud(Enemy):
    balance_state = 'dlc2_gd_Balance_Enemies_Humans.CrimsonLance.dlc2_Pawn_Balance_MasterMcCloud'
    underdome_cloned = 'gd_Balance_Enemies_Humans.CrimsonLance.Pawn_Balance_MasterMcCloud'
    pawn_name = "Master McCloud"
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, "Cannon")
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_MasterMcCloud')

        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.ECannon.Pool_MegaCannon')
        return super().on_enemy_death()


class UnderdomeSledge(Enemy):
    balance_state = 'dlc2_gd_Balance_Enemies_Humans.Bandits.Named.dlc2_Pawn_Balance_Sledge'
    underdome_cloned = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_Sledge'
    pawn_name = "Sledge"
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, "Sledge's Shotgun")
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_Sledge')

        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.CShotgun.Pool_Striker')
        return super().on_enemy_death()
    


class UnderdomeReaver(Enemy):
    balance_state = 'dlc2_gd_Balance_Enemies_Humans.Bandits.Named.dlc2_Pawn_Balance_Reaver'
    underdome_cloned = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_Reaver'
    pawn_name = "Reaver"
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, "Reaver's Edge")
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_Reaver')

        if roll_for_drop(VERY_LOW):
            remove_item(self.pawn.InvManager, "Reaver's Edge")
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SemiSniper.Pool_Penetrator_ReaversEdge')
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SemiSniper.Pool_Penetrator')
        return super().on_enemy_death()


class UnderdomeOneEyeJack(Enemy):
    balance_state = 'dlc2_gd_Balance_Enemies_Humans.Bandits.Named.dlc2_Pawn_Balance_OneEyeJack'
    underdome_cloned = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_OneEyeJack'
    pawn_name = "One-Eyed Jack"
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, "Madjack")
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_OneEyedJack')

        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Revolver.Pool_Defiler')
        return super().on_enemy_death()


class UnderdomeNineToes(Enemy):
    balance_state = 'dlc2_gd_Balance_Enemies_Humans.Bandits.Named.dlc2_Pawn_Balance_NineToes'
    underdome_cloned = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_NineToes'
    pawn_name = "Nine Toes"
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, 'The Clipper')
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_NineToes')

        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_Troll')
        if roll_for_drop(VERY_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.MP.Pool_Stalker')
        return super().on_enemy_death()


class UnderdomeTaylorKobb(Enemy):
    balance_state = 'dlc2_gd_Balance_Enemies_Humans.Bandits.Named.dlc2_Pawn_Balance_Kobb_Taylor'
    underdome_cloned = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_Kobb_Taylor'
    pawn_name = "Taylor Kobb"
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, 'The Roaster')
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_TaylorKobb')

        if roll_for_drop(VERY_LOW):
            remove_item(self.pawn.InvManager, 'The Roaster')
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Launchers.Pool_Rhino_TheRoaster')
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Launchers.Pool_Rhino')
        return super().on_enemy_death()   


class UnderdomeKingWeeWee(Enemy):
    balance_state = 'dlc2_gd_Balance_Enemies_Humans.Bandits.Named.dlc2_Pawn_Balance_KingWeeWee'
    underdome_cloned = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_KingWeeWee'
    pawn_name = "King Wee Wee"
    drop_chance = MEDIUM

    def on_enemy_death(self):
        remove_item(self.pawn.InvManager, 'The Spy')
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, "Wee Wee's Super Booster")
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsPools.CustomPools.KingWeeWee_TheSpy')
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Shields.ItemPool.Unique.KingWeeWee_Shield')
        else:
            self.items_to_drop.append('DedicatedDropsPools.CustomPools.KingWeeWee_TheSpy')

        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SMG.Pool_Bitch')        
        if roll_for_drop(VERY_LOW):
            self.items_to_drop.append('DedicatedDropsGear.Shields.Pools.Pool_Rose')
        return super().on_enemy_death()    


class UnderdomeHanz(Enemy):
    balance_state = 'dlc2_gd_Balance_Enemies_Humans.Bandits.Named.dlc2_Pawn_Balance_Hanz'
    underdome_cloned = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_Hanz'
    pawn_name = "Hanz"
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Repeaters.Pool_Violator')
        return super().on_enemy_death()


class UnderdomeFranz(Enemy):
    balance_state = 'dlc2_gd_Balance_Enemies_Humans.Bandits.Named.dlc2_Pawn_Balance_Franz'
    underdome_cloned = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_Franz'
    pawn_name = "Franz"
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SMG.Pool_Gasher')
        return super().on_enemy_death()


class UnderdomeBonehead(Enemy):
    balance_state = 'dlc2_gd_Balance_Enemies_Humans.Bandits.Named.dlc2_Pawn_Balance_Bonehead'
    underdome_cloned = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_Bonehead'
    pawn_name = "Bone Head"
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, 'Bone Shredder')
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_BoneHead')

        if roll_for_drop(VERY_LOW):
            remove_item(self.pawn.InvManager, 'Bone Shredder')
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SMG.Pool_BoneShredder_Savior')

        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.SMG.Pool_Savior')
        return super().on_enemy_death()    


class UnderdomeBaronFlynt(Enemy):
    balance_state = 'dlc2_gd_Balance_Enemies_Humans.Bandits.Named.dlc2_Pawn_Balance_BaronFlynt'
    underdome_cloned = 'gd_Balance_Enemies_Humans.Bandits.Named.Pawn_Balance_BaronFlynt'
    pawn_name = "Baron Flynt"
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if get_randomizer_value():
            remove_item(self.pawn.InvManager, 'Boom Stick')
            if roll_for_drop(MEDIUM):
                self.items_to_drop.append('DedicatedDropsRando.Weapons.Pools.Unique.Weapons_BaronFlynt')

        if roll_for_drop(VERY_LOW):
            remove_item(self.pawn.InvManager, 'Boom Stick')
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.CShotgun.Pool_FriendlyFire_Boomstick')
        if roll_for_drop(MEDIUM):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.CShotgun.Pool_FriendlyFire')
        return super().on_enemy_death()


class UnderdomePinky(Enemy):
    balance_state = 'dlc2_gd_Balance_Creatures.Skags.dlc2_Balance_Skag_Pinky'
    underdome_cloned = 'gd_Balance_Enemies_Creatures.Skags.Pawn_Balance_Skag_Pinky'
    pawn_name = 'Pinky'
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Revolver.Pool_Equalizer')
        return super().on_enemy_death()


class UnderdomeDigit(Enemy):
    balance_state = 'dlc2_gd_Balance_Creatures.Skags.dlc2_Balance_Skag_Digit'
    underdome_cloned = 'gd_Balance_Enemies_Creatures.Skags.Pawn_Balance_Skag_Digit'
    pawn_name = 'Digit'
    drop_chance = MEDIUM

    def on_enemy_death(self):
        if roll_for_drop(MEDIUM_LOW):
            self.items_to_drop.append('DedicatedDropsWeapons.Pools.Revolver.Pool_Anaconda')
        return super().on_enemy_death()



def do_underdome_drop(map_name:str):
    randomizer_dict = get_randomizer_dict()

    match map_name:
        case "dlc2_ruins_p":
            mission_path = "DedicatedDropsRando.Missions.Underdome.M_Angelic"
            spawn_den = find_object("PopulationOpportunityArea", "dlc2_ruins_p.TheWorld:PersistentLevel.PopulationOpportunityArea_0")
            item_name = "Angelic Ruins Round 3"

        case "dlc2_hellburb_p":
            mission_path = "DedicatedDropsRando.Missions.Underdome.M_HellBurb"
            spawn_den = find_object("PopulationOpportunityArea", "dlc2_hellburb_p.TheWorld:PersistentLevel.PopulationOpportunityArea_0")
            item_name = f"Hellburbia Round 3"

        case "dlc2_Gully_P":
            mission_path = "DedicatedDropsRando.Missions.Underdome.M_Gully"
            spawn_den = find_object("PopulationOpportunityArea", "dlc2_Gully_P.TheWorld:PersistentLevel.PopulationOpportunityArea_0")
            item_name = f"The Gully Round 3"

    dropped = False
    for i in range(3):
        if randomizer_dict[mission_path] == "Nothing":
            pool_def = find_object('ItemPoolDefinition', 'DedicatedDropsRando.Dud.DudPool')
            pool_def.BalancedItems[0].InvBalanceDefinition.InventoryDefinition.bAutomaticallyPickup = False
            dropped = True
        else:
            if roll_for_drop(50):
                path = randomizer_dict[mission_path].item_path
                load_package(path)
                pool_def = find_object("ItemPoolDefinition", path)
                dropped = True
            else:
                vanilla_pool_def = find_object("ItemPoolDefinition", 'DedicatedDropsRando.Hint.HintPool')
                inv_bal = find_object("InventoryBalanceDefinition", 'DedicatedDropsRando.Hint.HintBalanceDef')
                item_def = find_object("ItemDefinition", 'DedicatedDropsRando.Hint.hint_def')
                new_pool = construct_object(vanilla_pool_def.Class, spawn_den, template_obj=vanilla_pool_def)
                new_inv_bal = construct_object(inv_bal.Class, spawn_den, template_obj=inv_bal)
                new_item_def = construct_object(item_def.Class, spawn_den, template_obj=item_def)
                new_pool.BalancedItems[0].InvBalanceDefinition = new_inv_bal
                new_inv_bal.InventoryDefinition = new_item_def
                new_item_def.ItemName = item_name
                new_item = randomizer_dict[mission_path]
                if oidHintType.value:
                    hint_desc = randomizer_dict[mission_path].item_name
                else:
                    hint_desc = format_hint(new_item.hint_prefix, new_item.hint_suffix)
                new_item_def.CustomPresentations[0].Description = hint_desc
                new_item_def.CustomPresentations[1].Description = f"Drop chance: {50}%"

                pool_def = new_pool


        if pool_def:
            awesome_level = int(get_pc().Pawn.GetExpLevel() * oidALSlider.value)
            spawned_item = spawn_item_underdome(pool_def, spawn_den, awesome_level, get_pc().Pawn.GetExpLevel())
            spawned_item.DropFrom(spawn_den.Location, no_vel)

    update_tracker(get_location(mission_path), dropped)
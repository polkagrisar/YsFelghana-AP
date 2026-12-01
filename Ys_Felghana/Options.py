from dataclasses import dataclass
from Options import Toggle, Choice, Range, PerGameCommonOptions


class ExtraProgressive(Range):
    """
    Add more copies of Proggressive Equipment (Swords, Shields, Armors)
    Does NOT add extra bracelets if using with Progressive Bracelets
    """
    display_name = "More Progressive Equipment"
    range_start = 0
    range_end = 3
    default = 0

class KeyringItem(Choice):
    """
    Add a Keyring Item that give you the "Storehouse Key", "Ruins Key" and "Clock Tower Key" when you find it.
    dont_add = Don't add the Keyring Item and keep the 3 different keys as their separate items. (Vanilla)
    add_replace = Add 3 Keyring Items to the pool, removing the original Keys from the pool. (0 Different Keys, 3 Keyring Items that give all Keys)
    add_keep = Add 1 Keyring Item to the pool, but the 3 different Keys are kept in the pool. (3 different Keys, 1 Keyring Item that give all Keys)
    add_remove = Add 1 Keyring Item to the pool, removing the original Keys from the pool. (0 Different Keys, 1 Keyring Item that give all Keys)
    """
    display_name = "Keyring Item"
    option_dont_add = 0
    option_add_replace = 1
    option_add_keep = 2
    option_add_remove = 3
    default = 0
    

class ProgressiveBracelets(Toggle):
    """
    Combine the gemstones into extra bracelets, the first one you find will always give the bracelet, the rest will become gemstones.
    This will make it so there are 4 of each bracelet in the pool, instead of the usual 1.
    """
    display_name = "Progressive Bracelets"
    default = False

### Logic
class StatuePlacement(Choice):
    """
    How should the four Statues be placed?
    Randomized = They can be anywhere in the world
    Vanilla = They will be in their original locations (Beating the boss protecting them)
    """
    display_name = "Statue Placement"
    option_randomized = 0
    option_vanilla = 1
    default = 0

class StatuesRequired(Range):
    """
    How many Statues are required to enter Valestein Castle.
    """
    display_name = "Statues needed to enter Valestein Castle"
    range_start = 0
    range_end = 4
    default = 4

class BossesRequired(Range):
    """
    How many Bosses must be defeated to enter Genos Island.
    """
    display_name = "Bosses Required for Genos"
    range_start = 0
    range_end = 12
    default = 12

class SplitDoublejump(Choice):
    """
    If vanilla:
    There is one Double Jump item that grants the ability to Double Jump anywhere.
    If add:
    Add 5 area specific Double Jump items to the pool.
    "Double Jump - Quarry+" = You can double jump in Tigris Quarry and the Abandoned Mine.
    "Double Jump - Illburn+" = You can double jump in Illburn Ruins and the Lava Zone.
    "Double Jump - Mountain+" = You can double jump in the Elderm Mountains and the Icebound Cave. (also the room leading up to the mountain)
    "Double Jump - Castle+" = You can double jump in Valestein Castle, the Dungeons and the Clock Tower.
    "Double Jump - Genos+" = You can double jump on Genos Island.
    add_remove = Don't add the vanilla Double Jump item to the pool.
    add_keep = Also add the vanilla Double Jump item to the pool.
    """
    display_name = "Split the Double Jump into more items"
    option_vanilla = 0
    option_add_remove = 1
    option_add_keep = 2
    default = 0

class RoomSanity(Choice):
    """
    Makes it so that entering a room sends a location.
    This adds 180 locations, of which 37 are in Sphere 0.
    If on_full:
    Adds all 180 rooms as locations.
    If on_no_early:
    Adds 143 rooms as locations, skipping the 37 Sphere 0 rooms.
    If on_only_late:
    Adds 76 rooms as locations, adding the rooms from the "Lava Zone", the "Abandonded Mine", the "Icebound Cave",
    the "Castle Dungeon", the "Clock Tower" and "Genos Island".
    """
    display_name = "Entering new rooms sends locations"
    option_off = 0
    option_on_full = 1
    option_on_no_early = 2
    option_on_only_late = 3
    default = 0
    

class AutoItem(Choice):
    """
    If on:
    When you have them, the "Nightfire Gem" will automatically be equipped in any dark room,
    the "Firewyrm's Amulet" will automatically be equipped in any room with lava,
    and the "Stone Shoes" will automatically be equipped in any room with slippery floor.

    Note: They will not be equipped automatically if you have the "Spirit Cape" or the "Spirit Necklace" equipped
    """
    display_name = "Auto-equip Items"
    option_on = 1
    option_off = 0
    default = 1

class KatolAmount(Range):
    """
    How much Max Health you gain for each Katol Elixir you obtain.
    """
    display_name = "Health from Katol Elixir"
    range_start = 0
    range_end = 10
    default = 3

class BrociaSerumChange(Choice):
    """
    If vanilla:
    Brocia Serum is randomized into the pool and gives the Dash ability on use.
    Other choices:
    Dash is randomized into the pool as its own item, Brocia Serum does not give Dash, instead its use changes depending on the option chosen.

    If boss_level:
    Brocia Serum can be used any number of times, if used in the save-room before a boss, your level will be set to the recomended level for that boss.
    If boss_level_x:
    Brocia Serum can be used any number of times, if used in the save-room before a boss, your level will be set to the recomended level for that boss +X.
    If xpflask:
    Brocia Serum can be used any number of times, everytime it is used you will gain 10000 XP.
    """
    display_name = "How should Brocia Serum work"
    option_vanilla = 0
    option_boss_level = 1
    option_boss_level_1 = 2
    option_boss_level_2 = 3
    option_boss_level_3 = 4
    option_boss_level_4 = 5
    option_xpflask = 6
    default = 0

class BrociaSerumStart(Toggle):
    """
    If True:
    Start with the Brocia Serum.
    If False:
    The Brocia Serum is randomized into the Item Pool.
    """
    display_name = "Start with Brocia Serum"
    default  = False

class UseSwordAnywhere(Choice):
    """
    Let's you use the sword anywhere (also doublejump and any bracelet if you have it)
    Should have no actual impact on gameplay or logic
    """
    display_name = "Use the sword anywhere"
    option_true = 1
    option_false = 0
    default = 0

class DisableTraps(Toggle):
    """
    Remove all the default traps from the pool (10 of every trap) and replace them with filler.
    There are currently 2 traps.
    "Armless Trap"
    "Slippery Trap"
    Note: Does not remove or prevent traps being added by the Trap Filler option.
    """
    display_name = "Remove all Traps"
    default = False

class TrapFiller(Range):
    """
    Change a percentage of all filler items into Traps instead.
    Note: This is in addition to the 10 of each trap already in the pool (2 different traps for 20 traps at the moment)
    """
    display_name = "Replace filler with Traps"
    range_start = 0
    range_end = 100
    default = 0

@dataclass
class YsFelghanaOptions(PerGameCommonOptions):
    extra_progressive: ExtraProgressive
    progressive_bracelets: ProgressiveBracelets
    statue_placement: StatuePlacement
    statues_required: StatuesRequired
    bosses_required: BossesRequired
    auto_item: AutoItem
    keyring_item: KeyringItem
    brocia_serum_change: BrociaSerumChange
    brocia_start: BrociaSerumStart
    katol_amount: KatolAmount
    sword_anywhere: UseSwordAnywhere
    disable_traps: DisableTraps
    trap_filler: TrapFiller
    split_doublejump: SplitDoublejump
    room_sanity: RoomSanity
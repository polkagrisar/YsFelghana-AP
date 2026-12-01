from pymem import Pymem
from typing import Set
from .items_data import ITEMS
import threading
import time
import re

SWORD_PROGRESSION = [
    "Short Sword",       # index 0
    "Long Sword",        # Progressive Sword #1
    "Broad Sword",     # Progressive Sword #2
    "Banded Slayer",       # Progressive Sword #3
    "Battle Saber",      # Progressive Sword #4
    "Brave Sword",       # Progressive Sword #5
]

SHIELD_PROGRESSION = [
    "Wooden Shield",
    "Small Shield",
    "Large Shield",
    "Banded Shield",
    "Battle Shield",
    "Raval Shield",
]

ARMOR_PROGRESSION = [
    "Leather Armor",
    "Chain Mail",
    "Plate Mail",
    "Banded Mail",
    "Battle Armor",
    "Raval Armor",
]

SHOP_ITEMS = {
    "Long Sword":       "Redmont - Buy Long Sword",
    "Banded Slayer":    "Redmont - Buy Banded Slayer",
    "Large Shield":     "Redmont - Buy Large Shield",
    "Banded Shield":    "Redmont - Buy Banded Shield",
    "Chain Mail":       "Redmont - Buy Chain Mail",
    "Plate Mail":       "Redmont - Buy Plate Mail",
    "Banded Mail":      "Redmont - Buy Banded Mail",
    "Illusion Mirror":  "Redmont - Buy Illusion Mirror",
    "Amulet":           "Redmont - Buy Amulet",
    "Katol Elixir":     "Redmont - Buy Katol Elixir",
    "Spirit Necklace":  "Redmont - Buy Spirit Necklace",
}

REDMONT = {20, 21, 22, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34, 36, 43}
CASTLE_ENTRY = {40, 46, 160}
GENOS_UNLOCK = {41, 46, 206}
FREEZE_XP = {55, 65, 108, 115, 123, 81, 136, 157, 171, 185, 193, 204, 209, 224,
             69, 67, 128, 130, 83, 142, 158, 174, 188, 196, 206, 213, 226, 227, 228, 229}

OVERWORLD_ROOM = {37, 38, 47, 43, 44, 39, 45, 46, 40, 41}
QUARRY_ROOMS = {53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 67, 69}
MINE_ROOMS = {70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 83}
ILLBURN_ROOMS = {84, 85, 97, 86, 87, 98, 88, 89, 90, 91, 92, 94, 93, 95, 99, 100, 96, 101, 102, 103, 104, 108, 105 }
LAVA_AREA_ROOMS = {126, 109, 110, 111, 112, 113, 114, 115, 128, 116, 117, 118, 119, 122, 125, 120, 121, 123, 130, 124, 106} #116 Ventus Vanilla Room
MOUNTAIN_ROOMS = {131, 132, 133, 143, 144, 145, 146, 134, 135, 136, 142, 137, 138, 33, 139, 140}
ICE_CAVE_ROOMS = {147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159}
CASTLE_ROOMS = {160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 174, 189, 202, 175, 176, 177, 178, 179, 180, 184, 183, 185, 188, 182}
DUNGEON_ROOMS = {190, 191, 192, 193, 194, 196, 197}
CLOCK_TOWER_ROOMS = {198, 199, 200, 201, 202, 203, 204, 206, 208}
GENOS_ROOMS = {209, 213, 214, 215, 216, 217, 218, 219, 220, 224, 226, 227, 228, 229}

ROOMS_SPHERE_0 = {20, 21, 22, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34, 36, 43, 37, 38, 47, 43, 44, 39, 45, 46, 40, 41, 53, 54, 55, 57, 58, 59, 60, 61, 62, 63, 64, 65, 67}

DARK_ROOMS = {183, 70, 71, 72, 74, 75, 76, 77, 78, 79, 80}
LAVA_ROOMS = {184, 112, 113, 128, 116}
SLIPPERY_ROOMS = {163, 177, 83, 144, 145, 148, 149, 151, 152, 153, 154, 155, 158, 198, 199, 201, 202}


class YsMemory:
    def __init__(self, statues_required: int = 4, bosses_required: int = 12, brocia_serum_change: int = 0, sword_anywhere: int = 1, split_doublejump: int = 0, room_sanity: int = 0, katol_amount: int = 3):
        self.pm = Pymem("ysf_win_dx9.exe")
        self.base = self.pm.base_address
        self.module_base = self.base  # Fix: Set module_base to base address
        print(f"Attached to Ys! Base: {hex(self.base)}")


        ## --- list of items obtained --- ###
        self.progressive_sword_count = 0
        self.progressive_shield_count = 0
        self.progressive_armor_count = 0

        self.progressive_ignis_count = 0
        self.progressive_ventus_count = 0
        self.progressive_terra_count = 0

        self.obtained_ignis = 0
        self.obtained_ventus = 0
        self.obtained_terra = 0
        self.obtained_ruby = 0
        self.obtained_emerald = 0
        self.obtained_topaz = 0

        self.obtained_bool_items = {
            "Firewyrm's Amulet":    False,
            "Nightfire Gem":        False,
            "Stone Shoes":          False,
            "Spirit Cape":          False,
            "Silver Chimes":        False,
            "Spirit Necklace":      False,
            "Map of Felghana":      False,
            "Wing Talisman":        False,
            "Brocia Serum":         False,
            "Bob's Pendant":        False,
            "Silver Pendant":       False,
            "Storehouse Key":       False,
            "Ruins Key":            False,
            "Clock Tower Key":      False,
            "Mission Tablet":       False,
            "Organ Pipe":           False,
            "Ivory Key":            False,
            "Holy Cross":           False,
            "Jade Ring":            False,
            "Talisman of War":      False,
            "Augite Brooch":        False,
            "Lotus Hammer":         False,

            "Moonstar Statue":      False,
            "Sunset Statue":        False,
            "Darkness Statue":      False,
            "Light Statue":         False,

            "Dash":                 False,
        }

        self.obtained_doublejumps = {
            "Double Jump":             False,
            "Double Jump - Quarry+":   False,
            "Double Jump - Illburn+":  False,
            "Double Jump - Mountain+": False,
            "Double Jump - Castle+":   False,
            "Double Jump - Genos+":    False,
        }


        self.obtained_katol = 0
        self.obtained_amulet = 0
        self.obtained_mirror = 0
        self.used_katol = 0
        self.used_amulet = 0
        self.used_mirror = 0

        self.magic_wallet_count = 0
        self.obtained_xp = 0

        self.ruby_debt = 0
        self.emerald_debt = 0
        self.topaz_debt = 0
        self.raval_debt = 0
        self.berm_debt = 0

        self.actual_level = 0
        self.actual_xp = 0

        self.actual_katol = 0
        self.actual_mirror = 0
        self.actual_amulet = 0

        ## Options
        self.bosses_required = bosses_required
        self.statues_required = statues_required
        self.brocia_serum_change = brocia_serum_change
        self.sword_anywhere = sword_anywhere
        self.split_doublejump = split_doublejump
        self.room_sanity = room_sanity
        self.katol_amount = katol_amount

       
        
        self.menu_open_address = 0x00594768
        self.menu_open = 0

        self.show_hp_address = 0x0057EFB8
        self.current_hp_address = 0x005C4380
        self.max_hp_address = 0x0057EFC0

        self.katol_hp_address = 0x005C5470

        ON_ICE_ADDR = 0x0043057A
        self.value_ice_addr = ON_ICE_ADDR + 6

        #Traps
        self.active_traps = {}
        self.armless = False
        self.half_health = False

        #List of items you have recieved
        self.authorized_items = set()

        allowed_items = {
            "Short Sword",
            "Wooden Shield",
            "Leather Armor",
            "Map of Felghana",
            "Bob's Pendant",
            "Wing Talisman",
            "Ruby",
            "Emerald",
            "Topaz",
            "Katol Elixir",
            "Berm Leaves",
            "Amulet",
            "Illusion Mirror",
            "Armless Trap",
            "Slippery Trap",
            "Magic Wallet",
        }

        self.authorized_items.update(allowed_items)
        

        self.location_flags = {
            
            "Redmont - Return Bob's Pendant":   0xBC,         #Is completed at flag 0
            "Redmont - Give Hugo a Berm Leaves": 0xF8,        #Is completed at flag 0
            #"Redmont - Give Randolph the Jade Ring": 0x100,   #Is completed at flag 0, only in Inn
            #"Redmont - Sell the Jade Ring to Cynthia":   0X100,         #Is completed at flag 0, only in Store
            #"Redmont - Give Adonis the Lotus Hammer": 0x10C, #Is completed at flag 0, only in Store

            #Only trigger when in the store
            "Redmont - Buy Long Sword":       0x4,         #Same flags as the items #800 Gold
            "Redmont - Buy Banded Slayer":      0xC,       #Same flags as the items #24000 Gold
            "Redmont - Buy Large Shield":        0x20,     #Same flags as the items #2800 Gold
            "Redmont - Buy Banded Shield":      0x24,      #Same flags as the items #16000 Gold
            "Redmont - Buy Chain Mail":         0x34,      #Same flags as the items #650 Gold
            "Redmont - Buy Plate Mail":         0x38,      #Same flags as the items #3500 Gold
            "Redmont - Buy Banded Mail":          0x3C,    #Same flags as the items #18000 Gold
            "Redmont - Buy Illusion Mirror":   0xF0,       #Same flags as the items #50 Gold
            "Redmont - Buy Amulet":            0xF4,       #Same flags as the items #50 Gold
            "Redmont - Buy Katol Elixir":      0xFC,       #Same flags as the items #10000 Gold
            "Redmont - Buy Spirit Necklace":   0x5C,       #Same flags as the items #60000 Gold

            "Overworld - Pot by the Dock":      0x584,        
            "Quarry - Raval Ore x5 Chest":      0x490,
            "Quarry - Raval Ore x8 Chest":      0x498,
            #"Quarry - Open Storehouse Door":    0x2E0,
            "Quarry - Defeat Dularn":           0x2E4,
            "Quarry - Ignis Bracelet Chest":    0x48C,
            "Quarry - Defeat Ellefale":         0x2EC,
            "Quarry - Torch Ruby Chest":        0x49C,
            "Quarry - Pot Above Stairs":        0x594,
            "Quarry - Pot Under Stairs":        0x598,
            "Quarry - Pot Room After Dewey":    0x59C,
            "Quarry - Pot Outside Ellefale":    0x5A0,
            "Quarry - Bob's Pendant":           0xBC,
            "Quarry - Pot Bob's Pendant":       0x590,
            "Quarry - Pot Outside Mine":        0x58C,
            "Quarry - Pot Main Room Double Jump": 0x588,

            ### Illburn Ruins ###
            #"Illburn - Open Ruin Gate":         0x304,
            "Illburn - Small Shield Chest":     0x4C0,
            "Illburn - Raval Ore x6 Chest":     0x4C4,
            "Illburn - Raval Ore x12 Chest":    0x4BC,
            "Illburn - Katol Elixir Chest":     0x4CC,
            "Illburn - Ruby Chest":             0x4D4,
            "Illburn - Raval Ore x8 Chest":     0x4C8,
            "Illburn - Spirit Cape Chest":      0x4D0,
            "Illburn - Raval Ore x20 Chest":    0x4B8,
            "Illburn - Pot Early Left":         0x5B0,
            "Illburn - Pot Upper Room":         0x5A4,
            "Illburn - Pot Right":              0x5B4,
            "Illburn - Pot Katol Elixir Room":  0x5C0,
            "Illburn - Pot End":                0x5A8,
            "Illburn - Pot End Up":             0x5AC,
            "Illburn - Pot End Down 1":         0x5B8,
            "Illburn - Pot End Down 2":         0x5BC,
            "Illburn - Defeat Chester":         0x308,

            ### Zone of Lava ###
            "Lava - Raval Ore x18 Chest":       0x4F0,
            "Lava - Pot Above Chasm":           0x5C4,
            "Lava - Pot In Chasm":              0x5D0,
            "Lava - Pot Mozgouz Room":          0x5D4,
            "Lava - Pot Behind Rock Wall":      0x5E0,
            "Lava - Firewyrm's Amulet Chest":   0x4EC,
            "Lava - Broadsword Chest":          0x4DC,
            "Lava - Raval Ore x200 Chest":      0x4F8,
            "Lava - Pot Right":                 0x5D8,
            "Lava - Pot Cliff Decend Top":      0x5C8,
            "Lava - Pot Cliff Descend Bottom":  0x5CC,
            "Lava - Emerald Chest":             0x4E0,
            "Lava - Pot Ledge":                 0x5DC,
            "Lava - Katol Elixir Chest":        0x4F4,
            "Lava - Defeat Guilen":             0x310,
            "Lava - Defeat Gyalva":             0x314,
            "Lava - Raval Ore x12 Chest":       0x4D8,

            ### Abandoned Mine ###
            "Mine - Pot First Shaft Top":       0x5E8,
            "Mine - Pot First Shaft Right Room": 0x5EC,
            "Mine - Raval Ore x50 Chest":       0x4A0,	
            "Mine - Pot First Shaft Bottom":    0x5E4,
            "Mine - Pot Top of Stairs":         0x5F0,
            "Mine - Raval Ore x25 Chest":       0x4A4,
            "Mine - Emerald Chest":             0x4A8,
            "Mine - Pot Behind Bottom Stairs":  0x5F4,
            "Mine - Pot Cliff Ledge":           0x5F8,
            "Mine - Raval Ore x40 Chest":       0x5FC,
            "Mine - Katol Elixir Chest":        0x4AC,
            "Mine - Raval Ore x65 Chest":       0x4B4,
            "Mine - Raval Ore x200 Chest":      0x4B0,     
            "Mine - Pot behind Rock":           0x600,
            "Mine - Defeat Istersiva":          0x324,

            ### Elderm Mountains ###
            "Mountain - Pot After Drop":        0x604,
            "Mountain - Pot Before Cave":       0x608,
            "Mountain - Pot After Drop In Cave": 0x614,
            "Mountain - Raval Ore x90 Chest":   0x4FC,
            "Mountain - Raval Ore x50 Chest":   0x508,
            "Mountain - Raval Ore x70 Chest":   0x50C,
            "Mountain - Raval Ore x40 Chest":   0x500,
            "Mountain - Berm Leaves 1":         0x43C,
            "Mountain - Berm Leaves 2":         0x444,
            "Mountain - Berm Leaves 3":         0x448,
            "Mountain - Pot Secret Cliffside":  0x60C,
            "Mountain - Defeat Ligaty":         0x32C,
            "Mountain - Berm Leaves 4":         0x440,

            "Mountain - Pot Before Ice Cave":   0x610,
            "Mountain - Katol Elixir Chest":    0x504,
            "Cave - Pot 1 Ice Room":            0x618,
            "Cave - Pot 2 Ice Room":            0x61C,
            "Cave - Pot before Ice Room":       0x620,

            ### Icebound Cave ###
            "Cave - Topaz Chest":               0x510,
            "Cave - Stone Shoes Chest":         0x518,
            "Cave - Pot Ice Platform":          0x624,
            "Cave - Raval Ore x140 Chest":      0x514,
            "Cave - Pot 1 Past Shoes":          0x628,
            "Cave - Pot 2 Past Shoes":          0x62C,
            "Cave - Raval Ore x120 Chest":     0x51C,
            "Cave - Raval Ore x140 Chest 2":    0x520,
            "Cave - Pot Behind Ice":            0x630,
            "Cave - Katol Elixir Chest":        0x524,
            "Cave - Defeat Gildias":            0x340,

            ###Valestein Castle
            "Castle - Raval Ore x200 Chest":    0x528,
            "Castle - Pot Parkour Room":        0x63C,
            "Castle - Pot Under Parkour 1":     0x644,
            "Castle - Pot Under Parkour 2":     0x640,
            "Castle - Battle Armor Chest":      0x538,
            "Castle - Raval Ore x500 Chest":    0x534,
            "Castle - Pot Room Top of West Tower": 0x650,
            "Castle - Defeat Faleon":           0x35C,
            "Castle - Topaz Chest":             0x52C,
            "Castle - Pot Top Of East Tower":   0x638,
            "Castle - Raval Ore x250 Chest":    0x540,
            "Castle - Raval Ore x320 Chest":    0x53C,
            "Castle - Place Organ Pipe":        0x368,
            "Castle - Place Holy Cross":        0x36C,
            "Castle - Place Ivory Key":         0x364,
            "Castle - Pot Boulder Room 1":      0x648,
            "Castle - Pot Boulder Room 2":      0x64C,
            "Castle - Pot Lava Room":           0x654,
            "Castle - Battle Shield Chest":     0x548,
            "Castle - Raval Ore x380 Chest":    0x544,
            "Castle - Defeat Zellfel":          0x360,

            ### Castle Dungeon ###
            "Dungeon - Pot First Room Left":    0x660,
            "Dungeon - Pot Jump Area":          0x664,
            "Dungeon - Battle Saber Chest":     0x54C,
            "Dungeon - Pot First Room Stairs":  0x65C,
            "Dungeon - Defeat Zirduros":        0x374,
            #"Clock - Open Clock Tower Door":    0x37C,
            "Clock - Ruby Chest":               0x550,
        
            ### Clock Tower ###
            "Clock - Raval Ore x350 Chest":     0x554,
            "Clock - Pot Sunset Room":          0x66C,
            "Clock - Pot Darkness Room":        0x670,
            "Clock - Pot Light Room":           0x674,
            "Clock - Pot Room After Climb":     0x678,
            "Castle - Defeat Chester":          0x380,

            "Genos - Defeat Dularn":            0x38C,
            "Genos - Raval Ore x750 Chest":     0x67C,
            "Genos - Emerald Chest":            0x558,
            "Genos - Lotus Hammer Chest":       0x634,
            "Genos - Topaz Chest":              0x568,
            "Genos - Raval Ore x720 Chest":     0x680,
            "Genos - Silver Chimes Chest":      0x560,
            "Genos - Raval Ore x640 Chest":     0x55C,
            "Genos - Raval Armor Chest":        0x564,
            "Genos - Raval Ore x960 Chest":     0x56C,
            "Genos - Pot by Square Hole":       0x684,
            "Genos - Defeat Garland":           0x390,
        }

            ## ROOM SANITY ###
        if self.room_sanity > 0:

            if self.room_sanity == 1:
                self.location_flags.update({
                    "(ROOM) Redmont - Store #24": None,
                    "(ROOM) Redmont - Street #34": None,
                    "(ROOM) Redmont - Inn #20": None,
                    "(ROOM) Redmont - Inn room 1 #21": None,
                    "(ROOM) Redmont - Inn room 2 #22": None,
                    "(ROOM) Redmont - Aida's House #28": None,
                    "(ROOM) Redmont - Church #30": None,
                    "(ROOM) Redmont - Elena's House #29": None,
                    "(ROOM) Redmont - Harold's House #32": None,
                    "(ROOM) Redmont - Anya's House #31": None,
                    "(ROOM) Redmont - Mayor's House #27": None,
                    "(ROOM) Redmont - Mayor's Room 1 #25": None,
                    "(ROOM) Redmont - Mayor's Room 2 #26": None,
                    "(ROOM) Redmont - Save room #36": None,
                    "(ROOM) Overworld - Outside Redmont #43": None,
                    "(ROOM) Overworld - Towards Quarry #47": None,
                    "(ROOM) Overworld - Outside Quarry #37": None,
                    "(ROOM) Overworld - Towards Illburn #44": None,
                    "(ROOM) Overworld - Outside Illburn #38": None,
                    "(ROOM) Overworld - Towards Mountain #45": None,
                    "(ROOM) Overworld - Outside Mountain #39": None,
                    "(ROOM) Overworld - Towards Castle #46": None,
                    "(ROOM) Overworld - Outside Castle #40": None,
                    "(ROOM) Overworld - The Docks #41": None,
                    "(ROOM) Quarry - Entrance #53": None,
                    "(ROOM) Quarry - Shaft #54": None,
                    "(ROOM) Quarry - Storehouse Save room #55": None,
                    "(ROOM) Quarry - Mine door #57": None,
                    "(ROOM) Quarry - Room under Bob's pendant #58": None,
                    "(ROOM) Quarry - Bob's pendant room #59": None,
                    "(ROOM) Quarry - Storage with monsters #60": None,
                    "(ROOM) Quarry - Storage without monsters #61": None,
                    "(ROOM) Quarry - Decent room 1 #62": None,
                    "(ROOM) Quarry - Decent room 2 #63": None,
                    "(ROOM) Quarry - Room with Torch #64": None,
                    "(ROOM) Quarry - Ellefale Save room #65": None,
                    "(ROOM) Quarry - Ellefale Boss room #67": None,
                })
                
            if self.room_sanity in (1, 2):
                self.location_flags.update({
                    "(ROOM) Quarry - Storehouse Dularn room #69": None,
                    "(ROOM) Quarry - Storehouse Chest room #56": None,
                    "(ROOM) Illburn - Entrance #84": None,
                    "(ROOM) Illburn - Standalone house #85": None,
                    "(ROOM) Illburn - Road to ruins #97": None,
                    "(ROOM) Illburn - Corridor with upper room #86": None,
                    "(ROOM) Illburn - Upper room #87": None,
                    "(ROOM) Illburn - Road to inner ruins #98": None,
                    "(ROOM) Illburn - Corridor in inner ruins #88": None,
                    "(ROOM) Illburn - First Trap room #89": None,
                    "(ROOM) Illburn - Room with Red Chest #90": None,
                    "(ROOM) Illburn - Room with 3 torches #91": None,
                    "(ROOM) Illburn - Corridor in inner ruins #92": None,
                    "(ROOM) Illburn - Second Trap room #94": None,
                    "(ROOM) Illburn - Torch wall room #93": None,
                    "(ROOM) Illburn - Snakey Corridor #95": None,
                    "(ROOM) Illburn - Outside with breakable wall #99": None,
                    "(ROOM) Illburn - Behind Breakable wall #100": None,
                    "(ROOM) Illburn - Corridor start of end #96": None,
                    "(ROOM) Illburn - End with pot #101": None,
                    "(ROOM) Illburn - Crossroads room end #102": None,
                    "(ROOM) Illburn - End top room #103": None,
                    "(ROOM) Illburn - End bottom room #104": None,
                    "(ROOM) Illburn - Chester Boss room #108": None,
                    "(ROOM) Illburn - Being Sparta kicked #105": None,
                    "(ROOM) Mountain - Start of Mountain #131": None,
                    "(ROOM) Mountain - Second room #132": None,
                    "(ROOM) Mountain - Before first Cave #133": None,
                    "(ROOM) Mountain - First Cave entrance #143": None,
                    "(ROOM) Mountain - First Cave first room #144": None,
                    "(ROOM) Mountain - First Cave ice room #145": None,
                    "(ROOM) Mountain - First Cave second room #146": None,
                    "(ROOM) Mountain - After First Cave #134": None,
                    "(ROOM) Mountain - Climb to Ligaty #135": None,
                    "(ROOM) Mountain - Ligaty Save room #136": None,
                    "(ROOM) Mountain - Ligaty Boss room #142": None,
                    "(ROOM) Mountain - Path after Boss #137": None,
                    "(ROOM) Mountain - Outside Cabin #138": None,
                    "(ROOM) Mountain - Berhardt's Cabin #33": None,
                    "(ROOM) Mountain - Path after Cabin #139": None,
                    "(ROOM) Mountain - Outside Icebound Cave #140": None,
                    "(ROOM) Castle - Entrance #160": None,
                    "(ROOM) Castle - East wing entrance #161": None,
                    "(ROOM) Castle - East Spear Hallway #162": None,
                    "(ROOM) Castle - Ice bridge and balls #163": None,
                    "(ROOM) Castle - East Tower base #164": None,
                    "(ROOM) Castle - East Tower climb #165": None,
                    "(ROOM) Castle - East Tower top #166": None,
                    "(ROOM) Castle - East Tower top room #167": None,
                    "(ROOM) Castle - East Stairs to Courtyard #168": None,
                    "(ROOM) Castle - Parkour room #169": None,
                    "(ROOM) Castle - East Tower Basement #170": None,
                    "(ROOM) Castle - Faleon Save room #171": None,
                    "(ROOM) Castle - Faleon Boss room #174": None,
                    "(ROOM) Castle - Courtyard outside Chapel #202": None,
                    "(ROOM) Castle - Chapel #189": None,
                    "(ROOM) Castle - West wing entrance #175": None,
                    "(ROOM) Castle - West Spear hallway #176": None,
                    "(ROOM) Castle - Slippery boulder room #177": None,
                    "(ROOM) Castle - West Tower base #178": None,
                    "(ROOM) Castle - West Tower climb #179": None,
                    "(ROOM) Castle - West Tower top #180": None,
                    "(ROOM) Castle - West Tower top room #181": None,
                    "(ROOM) Castle - West Tower Basement #184": None,
                    "(ROOM) Castle - Dark room #183": None,
                    "(ROOM) Castle - Zellfel Save room #185": None,
                    "(ROOM) Castle - Zellfel Boss room #188": None,
                    "(ROOM) Castle - West Stairs to Courtyard #182": None,
                })

            if self.room_sanity in (1, 2, 3):
                self.location_flags.update({
                    "(ROOM) Lava - Falling to Lava Zone #126": None,
                    "(ROOM) Lava - Drop-Off save room #109": None,
                    "(ROOM) Lava - First room #110": None,
                    "(ROOM) Lava - Left above Firewyrm #111": None,
                    "(ROOM) Lava - First lavafloor #112": None,
                    "(ROOM) Lava - Lava road to chest #113": None,
                    "(ROOM) Lava - Descent lava area #114": None,
                    "(ROOM) Lava - Saveroom lava area #115": None,
                    "(ROOM) Lava - Guilen Boss room #128": None,
                    "(ROOM) Lava - Firewyrm pit #117": None,
                    "(ROOM) Lava - Mozgouz room #118": None,
                    "(ROOM) Lava - Room south #119": None,
                    "(ROOM) Lava - Room with Breakable wall #122": None,
                    "(ROOM) Lava - Behind Breakable wall #125": None,
                    "(ROOM) Lava - Right side area 1 #120": None,
                    "(ROOM) Lava - Room atop ledge #121": None,
                    "(ROOM) Lava - Save room with Brocia Serum #123": None,
                    "(ROOM) Lava - Gyalva Boss room #130": None,
                    "(ROOM) Lava - Room back to ruins #124": None,
                    "(ROOM) Lava - Room in ruins with gap #106": None,
                    "(ROOM) Mine - First room #70": None,
                    "(ROOM) Mine - Second room #71": None,
                    "(ROOM) Mine - First Mine Shaft #72": None,
                    "(ROOM) Mine - Story monument room #73": None,
                    "(ROOM) Mine - Right of First Mine Shaft #74": None,
                    "(ROOM) Mine - Room left of First Mine Shaft #75": None,
                    "(ROOM) Mine - Room with pond #76": None,
                    "(ROOM) Mine - Room with long gap to chest #77": None,
                    "(ROOM) Mine - Room under long gap #78": None,
                    "(ROOM) Mine - Second Mine Shaft #79": None,
                    "(ROOM) Mine - Cliff parkour #80": None,
                    "(ROOM) Mine - Istersiva Save room #81": None,
                    "(ROOM) Mine - Istersiva Boss room #83": None,
                    "(ROOM) Cave - Entrance #147": None,
                    "(ROOM) Cave - Large gap room #148": None,
                    "(ROOM) Cave - Ice room under gap #149": None,
                    "(ROOM) Cave - Road back to Large gap room #150": None,
                    "(ROOM) Cave - Ice Parkour #151": None,
                    "(ROOM) Cave - Ice room under Parkour #152": None,
                    "(ROOM) Cave - Stone Shoes Chest #153": None,
                    "(ROOM) Cave - Cave after Parkour #154": None,
                    "(ROOM) Cave - Large room #155": None,
                    "(ROOM) Cave - Vertical cave room #156": None,
                    "(ROOM) Cave - Gildias Save room #157": None,
                    "(ROOM) Cave - Gildias Boss room #159": None,
                    "(ROOM) Dungeon - Entrance #190": None,
                    "(ROOM) Dungeon - Bigger room #191": None,
                    "(ROOM) Dungeon - parkour room #192": None,
                    "(ROOM) Dungeon - Zirduros Save room #193": None,
                    "(ROOM) Dungeon - Zirduros Boss room #196": None,
                    "(ROOM) Dungeon - Prisoner room #194": None,
                    "(ROOM) Dungeon - Outside Clock Tower #197": None,
                    "(ROOM) Clock - Moonstar Statue room #198": None,
                    "(ROOM) Clock - Sunset Statue room #199": None,
                    "(ROOM) Clock - Darkness Statue room #201": None,
                    "(ROOM) Clock - Light Statue room #202": None,
                    "(ROOM) Clock - Top of Clock Tower #203": None,
                    "(ROOM) Clock - Chester2 Boss Save room #204": None,
                    "(ROOM) Clock - Chester2 Boss room #206": None,
                    "(ROOM) Clock - Top of Castle #208": None,
                    "(ROOM) Genos - On the Boat #211": None,
                    "(ROOM) Genos - Dularn2 Save room #209": None,
                    "(ROOM) Genos - Dularn2 Boss room #213": None,
                    "(ROOM) Genos - Huge multiscreen room #214": None,
                    "(ROOM) Genos - Dark Shrine Second room #215": None,
                    "(ROOM) Genos - Room with drop #216": None,
                    "(ROOM) Genos - Side room #217": None,
                    "(ROOM) Genos - Room under drop #218": None,
                    "(ROOM) Genos - Deeper into Shrine #219": None,
                    "(ROOM) Genos - Room with drop to Final Boss #220": None,
                    "(ROOM) Genos - Final Save room #224": None,
                    "(ROOM) Genos - Garland Boss room #226": None,
                    "(ROOM) Genos - Elevator to Galbalan #227": None,
                    "(ROOM) Genos - Galbalan Boss room #228": None,
                    "(ROOM) Genos - Galbalan Boss Battle #229": None,
                })


        self.story_flags = {
            # "Location Name": memory_address_or_offset,
            "Quarry Entrance Paul": 0x2D0,
            #"Mine Edgar before Ellefale": 0x005C5768,
            "Quarry Boss Beaten - Chester": 0x2F0,
            "Quarry Boss Beaten - Mayor": 0x2F4,
            "Quarry Boss Beaten - Elena": 0x2F8,
            "Quarry Show Pendant": 0x2DC,

            "Lava Boss Beaten - Chester": 0x318,
            "Lava Boss Beaten - Mayor":	0x320,
            "Lava Boss Beaten - Elena": 0x31C,

            "Current Location": 0x850, #8 = Quarry
            "Teleport Location": 0x19C,
            "Overworld - Escort Quest": 0x3B4, #Is completed at flag 3

            "Spawn Ligaty": 0x328,
            #"Skip Dogi Stab": 0x344,
            "Valestein - First Bell": 0x34C,
            "Open Valestein Castle": 0x348,
            "Open Cave": 0x344,   #Address for when Dogi is stabbed

            "Sword Equipped": 0x1D4,
            "Shield Equipped": 0x1DC,
            "Armor Equipped": 0x1D8,

            "Open Castle Doors": 0x35C,
            "Use Sword Anywhere": 0x1FC,

            "Open Castle Dungeon": 0x370,                         #Always open the Castle Dungeon
            "Top of Castle Cutscene": 0x384,   #Opens Genos //Always 0 in town
            "At Genos Island": 0x388,    #Needed to talk to Dogi, so don't skip Set as win condtion for now
            "Defeat Galbanan": 0x3A8, #The Goal
        }

    def safe_read_int(self, address: int, default: int = 0) -> int:
        """Safely read an int from memory. Returns default on failure."""
        try:
            if not address or address < 0x10000:
                return default
            return self.pm.read_int(address)
        except Exception:
            return default

    def safe_write_int(self, address: int, value: int) -> bool:
        """Safely write an int to memory. Returns True if successful."""
        try:
            if not address or address < 0x10000:
                return False
            self.pm.write_int(address, value)
            return True
        except Exception:
            return False

# Safe Pointer Resolution
    def get_pointer_address(self, base_offset, offsets):
        try:
            addr = self.pm.read_int(self.base + base_offset)
            if not addr:
                return 0
            for offset in offsets[:-1]:
                addr = self.pm.read_int(addr + offset)
                if not addr:
                    return 0
            return addr + offsets[-1]
        except Exception:
            return 0

    def get_flag_address(self, offset: int) -> int:
        try:
            base_ptr = self.item_base
            if not base_ptr or base_ptr < 0x10000:
                return 0

            return base_ptr + offset
        except Exception:
            return 0

    @property
    def item_base(self):
        # Resolve base pointer dynamically
        return self.get_pointer_address(0x000028B0, [0x0])

    @property
    def gold_address(self):
        return self.get_pointer_address(0x000DA69C, [0x0])

    @property
    def raval_address(self):
        return self.get_pointer_address(0x000028B0, [0x200])


    @property
    def equipped_accessory_id(self):
        return self.get_pointer_address(0x0033C80, [0x0])

    @property
    def room_id_address(self):
        return self.base + 0x1C4238

    @property
    def current_level(self):
        return self.base + 0x1C43B0

    @property
    def xp_address(self):
        return self.base + 0x1C4398

    def get_room_id(self) -> int:
        return self.safe_read_int(self.room_id_address)

    def skip_story_flags(self, checked_names: set = None):
        if not self.pm or not self.item_base:
            return

        def safe_write(flag_key, value):
            offset = self.story_flags.get(flag_key)
            if offset is None:
                return
            addr = self.get_flag_address(offset)
            self.safe_write_int(addr, value)

        def safe_read(flag_key, default=0):
            offset = self.story_flags.get(flag_key)
            if offset is None:
                return default
            addr = self.get_flag_address(offset)
            return self.safe_read_int(addr, default)

        room = self.get_room_id()

        try:

            # Force basic story flags
            safe_write("Quarry Entrance Paul", 1)
            safe_write("Quarry Show Pendant", 1)
            safe_write("Quarry Boss Beaten - Chester", 1)
            safe_write("Quarry Boss Beaten - Mayor", 1)
            safe_write("Quarry Boss Beaten - Elena", 1)
            safe_write("Valestein - First Bell", 1)
            safe_write("Spawn Ligaty", 1)
            safe_write("Lava Boss Beaten - Chester", 1)
            safe_write("Lava Boss Beaten - Elena", 1)
            safe_write("Overworld - Escort Quest", 3)
            safe_write("Open Cave", 1)

            if self.armless:
                safe_write("Use Sword Anywhere", 1)
            elif self.sword_anywhere or room not in REDMONT:
                safe_write("Use Sword Anywhere", 0)

            #nop_chest = self.get_pointer_address(0x00001214, [0x944])
            #move_chest = self.get_pointer_address(0x000049E4, [0x2C8])
            #walk_talk = self.get_pointer_address(0x00008EEC, [0x0])

            #if room != 24:
                #if self.safe_read_int(nop_chest) == 1:
                #    self.safe_write_int(nop_chest, 0)
                #f self.safe_read_int(move_chest) == 1:
                #    self.safe_write_int(move_chest, 0)
                #if self.safe_read_int(walk_talk) in (1, 2):
                #    self.safe_write_int(walk_talk, 0)

            if room in REDMONT:
                safe_write("At Genos Island", 1)
            else:
                safe_write("At Genos Island", 0)

            #Open Castle Dungeons
            #if self.open_dungeon:
            #    safe_write("Open Castle Dungeon", 1)

            #Using a Brocia Serum
            if "Brocia Serum" in self.authorized_items:
                brocia_addr = self.get_item_address("Brocia Serum")
                value = self.safe_read_int(brocia_addr)

                if value > 1:
                    self.safe_write_int(self.get_item_address("Brocia Serum"), 1)
                    value = 1

                if value == 0:
                    self.use_brocia()
                    self.safe_write_int(self.get_item_address("Brocia Serum"), 1)              


            # Abandoned Mine door control
            if room in (55, 57):
                if self.has_item("Nightfire Gem"):
                    safe_write("Lava Boss Beaten - Mayor", 1)
                else:
                    safe_write("Lava Boss Beaten - Mayor", 0)

            # Open Valestein Castle
            if self.has_enough_statues():
                safe_write("Open Valestein Castle", 1)
            else:
                if room in REDMONT and safe_read("Teleport Location") != 4:
                    safe_write("Open Valestein Castle", 1)
                elif safe_read("Teleport Location") == 0 and room not in CASTLE_ENTRY:
                    safe_write("Open Valestein Castle", 1)
                elif safe_read("Teleport Location") == 4:
                    safe_write("Open Valestein Castle", 0)
                elif room in CASTLE_ENTRY:
                    safe_write("Open Valestein Castle", 0)
                else:
                    safe_write("Open Valestein Castle", 0)


            if room == 40 and safe_read("Teleport Location") == 4: #Should fix the bug where if you teleport to the castle
                safe_write("Teleport Location", 0)                 #and walk to Redmont, the Town state does not change
                

            # Open the way to Genos Island
            if self.has_enough_bosses(checked_names) and room in GENOS_UNLOCK:
                safe_write("Top of Castle Cutscene", 1)
            elif room in (204, 206, 208):
                safe_write("Top of Castle Cutscene", 1)
            else:
                safe_write("Top of Castle Cutscene", 0)


            #Experiments
            #safe_write("Teleport Location", 0) (Works) Can be used to force the teleport location to change to what you want. 0 = Redmont

            

        except Exception:
            pass

    def has_enough_statues(self) -> bool:
        statues = [
            "Moonstar Statue",
            "Sunset Statue",
            "Darkness Statue",
            "Light Statue",
        ]
        obtained = sum(1 for statue in statues if self.has_item(statue))
        return obtained >= self.statues_required

    def has_enough_bosses(self, checked_names: set = None) -> bool:
        bosses = [
            "Quarry - Defeat Dularn",
            "Quarry - Defeat Ellefale",
            "Illburn - Defeat Chester",
            "Lava - Defeat Guilen",
            "Lava - Defeat Gyalva",
            "Mine - Defeat Istersiva",
            "Mountain - Defeat Ligaty",
            "Cave - Defeat Gildias",
            "Castle - Defeat Faleon",
            "Castle - Defeat Zellfel",
            "Dungeon - Defeat Zirduros",
            "Castle - Defeat Chester",
            "Genos - Defeat Dularn",
            "Genos - Defeat Garland",
        ]
        
        if checked_names is None:
            checked_names = set()

        # Checks if boss is recorded locally OR synced from the server
        defeated_count = sum(
            1 for b in bosses 
            if b in checked_names or self.is_location_checked(b)
        )        
        return defeated_count >= self.bosses_required

    def has_bosses(self, checked_names: set = None) -> int:
        bosses = [
            "Quarry - Defeat Dularn",
            "Quarry - Defeat Ellefale",
            "Illburn - Defeat Chester",
            "Lava - Defeat Guilen",
            "Lava - Defeat Gyalva",
            "Mine - Defeat Istersiva",
            "Mountain - Defeat Ligaty",
            "Cave - Defeat Gildias",
            "Castle - Defeat Faleon",
            "Castle - Defeat Zellfel",
            "Dungeon - Defeat Zirduros",
            "Castle - Defeat Chester",
            "Genos - Defeat Dularn",
            "Genos - Defeat Garland",
        ]
        
        if checked_names is None:
            checked_names = set()

        # Checks if boss is recorded locally OR synced from the server
        defeated_count = sum(
            1 for b in bosses 
            if b in checked_names or self.is_location_checked(b)
        )        
        return defeated_count

    def get_room_id(self) -> int:
        return self.safe_read_int(self.room_id_address)

    def debt_increase(self, location_name: str):
        if not isinstance(location_name, str):
            return
        
        if "Raval Ore" in location_name:
            match = re.search(r"Raval Ore x(\d+)", location_name)
            if match:
                amount = int(match.group(1))
                self.raval_debt += amount
                ##print(f"[Debt] +{amount} Raval debt (Total debt: {self.raval_debt})")

        elif location_name in ("Quarry - Torch Ruby Chest", "Illburn - Ruby Chest", "Clock - Ruby Chest"):
            self.ruby_debt += 1

        elif location_name in ("Lava - Emerald Chest", "Mine - Emerald Chest", "Genos - Emerald Chest"):
            self.emerald_debt += 1
        elif location_name in ("Cave - Topaz Chest", "Castle - Topaz Chest", "Genos - Topaz Chest"):
            self.topaz_debt += 1
        elif "Berm Leaves" in (location_name):
            self.berm_debt += 1

    def debt_collector(self):
        try:
            if not self.item_base:
                return

            current_raval = self.get_raval()
            current_ruby = self.safe_read_int(self.get_item_address("Ruby"))
            current_emerald = self.safe_read_int(self.get_item_address("Emerald"))
            current_topaz = self.safe_read_int(self.get_item_address("Topaz"))
            current_berm = self.safe_read_int(self.get_item_address("Berm Leaves"))

            if self.raval_debt > 0 and current_raval >= self.raval_debt:
                new_value = current_raval - self.raval_debt
                self.set_raval(new_value)
                ##print(f"[Debt] Removed {self.raval_debt} Raval Ore (now {new_value})")
                self.raval_debt = 0

            if self.ruby_debt > 0 and current_ruby >= self.ruby_debt:
                self.safe_write_int(self.get_item_address("Ruby"), current_ruby - self.ruby_debt)
                self.ruby_debt = 0

            if self.emerald_debt > 0 and current_emerald >= self.emerald_debt:
                self.safe_write_int(self.get_item_address("Emerald"), current_emerald - self.emerald_debt)
                self.emerald_debt = 0

            if self.topaz_debt > 0 and current_topaz >= self.topaz_debt:
                self.safe_write_int(self.get_item_address("Topaz"), current_topaz - self.topaz_debt)
                self.topaz_debt = 0

            if self.berm_debt > 0 and current_berm == 1:
                self.safe_write_int(self.get_item_address("Berm Leaves"), -1)
                self.berm_debt = 0
            elif self.berm_debt > 0 and current_berm > 1:
                self.safe_write_int(self.get_item_address("Berm Leaves"), current_berm - self.berm_debt)
                self.berm_debt = 0



        except Exception:
            # Silently ignore all memory errors during loading/transitions
            pass

    def is_location_checked(self, location_name: str) -> bool:
        offset = self.location_flags.get(location_name)

        room = self.get_room_id()

        if location_name not in self.location_flags:
            return False

        ## ROOM SANITY
        if location_name.startswith("(ROOM)"):

            current_room = 0
            match = re.search(r"#(\d+)", location_name)
            if match:
                current_room = int(match.group(1))
            else:
                print(f"[DEBUG] Room #Number is missing from: '{location_name}'")

            return current_room == room

        
        if offset is None:
            return False

        addr = self.get_flag_address(offset)
        value = self.safe_read_int(addr)


        # Only send the check for a store item if you are in the Store and have the unlocked tier
        store_list = [
            "Redmont - Buy Long Sword",   "Redmont - Buy Banded Slayer",
            "Redmont - Buy Large Shield", "Redmont - Buy Banded Shield", 
            "Redmont - Buy Chain Mail", "Redmont - Buy Plate Mail",
            "Redmont - Buy Banded Mail", "Redmont - Buy Illusion Mirror",
            "Redmont - Buy Amulet", "Redmont - Buy Katol Elixir",
            "Redmont - Buy Spirit Necklace",
        ]


        if location_name in store_list:
            if room != 24:
                return False
            if location_name in ("Redmont - Buy Amulet", "Redmont - Buy Illusion Mirror"):
                return value == 1
            elif location_name in ("Redmont - Buy Long Sword", "Redmont - Buy Chain Mail"):
                if self.magic_wallet_count > 0:
                    return value == 1
            elif location_name in ("Redmont - Buy Large Shield", "Redmont - Buy Plate Mail"):
                if self.magic_wallet_count > 1:
                    return value == 1
            elif location_name in ("Redmont - Buy Banded Shield", "Redmont - Buy Katol Elixir"):
                if self.magic_wallet_count > 2:
                    return value == 1
            elif location_name in ("Redmont - Buy Banded Slayer", "Redmont - Buy Banded Mail"):
                if self.magic_wallet_count > 3:
                    return value == 1
            elif location_name == "Redmont - Buy Spirit Necklace":
                if self.magic_wallet_count > 4:
                    return value == 1
            else:
                return False

        if location_name == "Redmont - Return Bob's Pendant" and room in (28, 30):
            return value == 0
        elif location_name == "Redmont - Return Bob's Pendant" and room not in (28, 30):
            return False
        
        if location_name == "Redmont - Give Hugo a Berm Leaves" and room in (30, 34): #or location_name == "Redmont - Give Adonis the Lotus Hammer":
            return value == 0
        elif location_name == "Redmont - Give Hugo a Berm Leaves" and room not in (30, 34): #or location_name == "Redmont - Give Adonis the Lotus Hammer":
            return False

        #if  location_name == "Redmont - Give Randolph the Jade Ring" and room == 20:
        #    return value == 0
        #elif location_name == "Redmont - Give Randolph the Jade Ring" and room != 20:
        #    return False

        #if  location_name == "Redmont - Sell the Jade Ring to Cynthia" and room == 24:
        #    return value == 0
        #elif location_name == "Redmont - Sell the Jade Ring to Cynthia" and room != 24:
        #    return False

        return value == 1

    def get_gold(self):
        return self.safe_read_int(self.gold_address)
    
    def set_gold(self, value: int):
        self.safe_write_int(self.gold_address, value)

    def add_gold(self, amount: int):
        current = self.get_gold()
        self.set_gold(current + amount)

    def give_xp(self, amount: float):
        current_xp = self.pm.read_float(self.xp_address)
        self.pm.write_float(self.xp_address, current_xp + float(amount))
        ##print(f"[AP] Granted {amount} XP! New Total: {current_xp + float(amount)}")

    def set_xp(self, value: float):
        """Set total XP (float at module+0x1C4398)."""
        addr = self.base + 0x1C4398
        value = float(value)
        try:
            # Primary
            self.pm.write_float(addr, value)
        except Exception as e:
            print(f"[set_xp] write_float failed: {e}")

    def set_level(self, value: int):
        self.safe_write_int(self.current_level, value)

    def get_raval(self):
        return self.safe_read_int(self.raval_address)

    def set_raval(self, value: int):
        self.safe_write_int(self.raval_address, max(0, value))

    def add_raval(self, amount: int):
       
        current = self.get_raval()
        self.set_raval(current + amount)

    def get_item_address(self, item_name):
        if item_name not in ITEMS:
            raise ValueError(f"Item '{item_name}' not found")
        offset = ITEMS[item_name]
        if offset is None or not self.item_base:
            return 0
        
        return self.item_base + offset

    def has_item(self, item_name):
        addr = self.get_item_address(item_name)
        return self.safe_read_int(addr) > 0

    def give_item(self, item_name):
        addr = self.get_item_address(item_name)
        if addr:
            self.authorized_items.add(item_name)
            self.pm.write_int(addr, 1)

    def give_incremental_item(self, item_name):
        addr = self.get_item_address(item_name)
        if addr:
            try:
                value = self.pm.read_int(addr)
                if (value < 0):
                    value += 1
                self.pm.write_int(addr, value + 1)

                if item_name == "Amulet":
                    self.actual_amulet += 1
                if item_name == "Illusion Mirror":
                    self.actual_mirror += 1

                print(f"Gained +1: {item_name}")
            except Exception as e:
                print(f"Failed to give incremental item {item_name}: {e}")

    def remove_item(self, item_name):

        removed_on_zero = {"Dash", "Double Jump"}

        set_remove = -1

        if item_name in removed_on_zero:
            set_remove = 0
        
        addr = self.get_item_address(item_name)
        if addr:
            self.pm.write_int(addr, set_remove)

    def get_checked_locations(self) -> set:
        return {name for name in self.location_flags if self.is_location_checked(name)}

    def give_keys(self):
        
        self.obtained_bool_items["Storehouse Key"] = True
        self.give_item("Storehouse Key")

        self.obtained_bool_items["Ruins Key"] = True
        self.give_item("Ruins Key")

        self.obtained_bool_items["Clock Tower Key"] = True
        self.give_item("Clock Tower Key")

    def get_equipped_accessory(self):
        addr = self.equipped_accessory_id
        if addr:
            return self.safe_read_int(addr)
        return None

    def auto_equip_accessory(self):
        room = self.get_room_id()
        if  (room in DARK_ROOMS
            and self.has_item("Nightfire Gem")
            and self.safe_read_int(self.equipped_accessory_id) != 18):
                self.safe_write_int(self.equipped_accessory_id, 18)
        if  (room in LAVA_ROOMS
            and self.has_item("Firewyrm's Amulet")
            and self.safe_read_int(self.equipped_accessory_id) != 19):
                self.safe_write_int(self.equipped_accessory_id, 19)
        if  (room in SLIPPERY_ROOMS
            and self.has_item("Stone Shoes")
            and self.safe_read_int(self.equipped_accessory_id) != 20):
                self.safe_write_int(self.equipped_accessory_id, 20)

    def auto_equipment(self, gear: str):

        if gear == "Sword":
            equipped_id = min(self.progressive_sword_count, 5)
            self.safe_write_int(self.get_flag_address(self.story_flags["Sword Equipped"]), equipped_id)

        if gear == "Shield":
            equipped_id = min(6 + self.progressive_shield_count, 11)
            self.safe_write_int(self.get_flag_address(self.story_flags["Shield Equipped"]),  equipped_id)

        if gear == "Armor":
            equipped_id = min(12 + self.progressive_armor_count, 17)
            self.safe_write_int(self.get_flag_address(self.story_flags["Armor Equipped"]), equipped_id)

    def strip_items(self):
        ## Remove all the items you can buy in the store, so that they don't autosend locations
        mirror_addr = self.get_item_address("Illusion Mirror")
        amulet_addr = self.get_item_address("Amulet")
    
        mirror_val = self.safe_read_int(mirror_addr)
        if mirror_val != -1:
            self.actual_mirror = mirror_val

        amulet_val = self.safe_read_int(amulet_addr)
        if amulet_val != -1:
            self.actual_amulet = amulet_val

        for item_name in SHOP_ITEMS:
            addr = self.get_item_address(item_name)
            if addr:
                self.safe_write_int(addr, -1)

    def restore_other_shop_items(self):
        
        self.safe_write_int(self.get_item_address("Illusion Mirror"), self.actual_mirror)
        self.safe_write_int(self.get_item_address("Amulet"), self.actual_amulet)

    def use_brocia(self):
        if self.brocia_serum_change == 0:
            self.obtained_bool_items["Dash"] = True
            return

        #Give yourself a flat 10000xp
        if self.brocia_serum_change == 6:
            self.give_xp(10000.0)
            return

        
        if self.brocia_serum_change not in (1, 2, 3, 4, 5):
            return

        #Set your level to the boss level
        boss_level = self.brocia_serum_change -1
        room = self.get_room_id()        

        room_base = {
            55: 6,
            65: 7,
            108: 13,
            115: 16, 
            123: 18,
            81: 23,
            136: 26,
            157: 31,
            171: 33,
            185: 36,
            193: 39,
            204: 42,
            209: 44,
            224: 50,
        }

        xp_table = {
        6: 3801.0,          7: 5477.0,        8: 7457.0,        9: 9743.0,
        10: 12334.0,        11: 15229.0,      12: 18430.0,      13: 21936.0,
        14: 25747.0,        15: 29863.0,      16: 34284.0,      17: 39011.0,
        18: 44042.0,        19: 49378.0,      20: 55020.0,      21: 60967.0,
        22: 67218.0,        23: 73775.0,      24: 80637.0,      25: 87804.0,
        26: 95276.0,        27: 103053.0,     28: 111135.0,     29: 119523.0,
        30: 128215.0,       31: 137212.0,     32: 146515.0,     33: 156123.0,
        34: 166035.0,       35: 176253.0,     36: 186776.0,     37: 197604.0,
        38: 208737.0,       39: 220175.0,     40: 231918.0,     41: 243967.0,
        42: 256320.0,       43: 268978.0,     44: 281942.0,     45: 295211.0, 
        46: 308784.0,       47: 322663.0,     48: 336847.0,     49: 351336.0,
        50: 366130.0,       51: 381229.0,     52: 396634.0,     53: 412343.0,
        54: 428357.0,       55: 444677.0,     56: 461301.0,     57: 478231.0,
        58: 495466.0,       59: 513006.0,     60: 530851.0,
        }

        base = room_base.get(room)
        if base is None:
            return

        
        become_level = base + boss_level
        become_xp = xp_table.get(become_level)

        if become_xp is None:
            return
        
        self.set_xp(become_xp)
        self.set_level(become_level)


    ## HANDLERS

    def inventory_handler(self):

        room = self.get_room_id()

        if room in (34, 24):
            #Strip equipment and keep inventory stripped
            self.strip_items()
            return

        # Don't update the inventory while in Redmont streets or Redmont Store
        elif room not in (34, 24):

        #Swords, Shields, Armors
            # Sword handler
            for i in range(min(self.progressive_sword_count + 1, len(SWORD_PROGRESSION))):
                if not self.has_item(SWORD_PROGRESSION[i]):
                    self.give_item(SWORD_PROGRESSION[i])
            # Shield handler
            for i in range(min(self.progressive_shield_count + 1, len(SHIELD_PROGRESSION))):
                if not self.has_item(SHIELD_PROGRESSION[i]):
                    self.give_item(SHIELD_PROGRESSION[i])
            # Armor handler
            for i in range(min(self.progressive_armor_count + 1, len(ARMOR_PROGRESSION))):
                if not self.has_item(ARMOR_PROGRESSION[i]):
                    self.give_item(ARMOR_PROGRESSION[i])

        #Remove Equipment you should not have
            for i, sword in enumerate(SWORD_PROGRESSION):
                if i > self.progressive_sword_count:
                    if self.has_item(sword):
                        self.remove_item(sword)

            for i, shield in enumerate(SHIELD_PROGRESSION):
                if i > self.progressive_shield_count:
                    if self.has_item(shield):
                        self.remove_item(shield)

            for i, armor in enumerate(ARMOR_PROGRESSION):
                if i > self.progressive_armor_count:
                    if self.has_item(armor):
                        self.remove_item(armor)

        ## Bracelets, Gems
            if self.obtained_ignis or self.progressive_ignis_count > 0:
                if not self.has_item("Ignis Bracelet"):
                    self.give_item("Ignis Bracelet")

            elif self.has_item("Ignis Bracelet"):
                self.remove_item("Ignis Bracelet")

            if self.obtained_ruby > 0:
                self.safe_write_int(self.get_item_address("Ruby"), self.obtained_ruby)
            elif self.progressive_ignis_count > 1:
                self.safe_write_int(self.get_item_address("Ruby"), self.progressive_ignis_count-1)

            if self.obtained_ventus or self.progressive_ventus_count > 0:
                if not self.has_item("Ventus Bracelet"):
                    self.give_item("Ventus Bracelet")

            elif self.has_item("Ventus Bracelet"):
                self.remove_item("Ventus Bracelet")

            if self.obtained_emerald > 0:
                self.safe_write_int(self.get_item_address("Emerald"), self.obtained_emerald)
            elif self.progressive_ventus_count > 1:
                self.safe_write_int(self.get_item_address("Emerald"), self.progressive_ventus_count-1)

            if self.obtained_terra or self.progressive_terra_count > 0:
                if not self.has_item("Terra Bracelet"):
                    self.give_item("Terra Bracelet")

            elif self.has_item("Terra Bracelet"):
                self.remove_item("Terra Bracelet")

            if self.obtained_topaz > 0:
                self.safe_write_int(self.get_item_address("Topaz"), self.obtained_topaz)
            elif self.progressive_terra_count > 1:
                self.safe_write_int(self.get_item_address("Topaz"), self.progressive_terra_count-1)


        ## Boolean items
            bool_list = self.obtained_bool_items
            for item in bool_list:
                if bool_list[item] == True and not self.has_item(item):
                    self.give_item(item)
                elif bool_list[item] == False and self.has_item(item):
                    self.remove_item(item)

        ## Double Jump
            self.doublejump_handler()

    def doublejump_handler(self):
        dj_list = self.obtained_doublejumps
        room = self.get_room_id()

        can_doublejump = dj_list.get("Double Jump", False)

        if not can_doublejump:
            if room in (QUARRY_ROOMS | MINE_ROOMS):
                can_doublejump = dj_list.get("Double Jump - Quarry+", False)
            elif room in (ILLBURN_ROOMS | LAVA_AREA_ROOMS):
                can_doublejump = dj_list.get("Double Jump - Illburn+", False)
            elif room in (MOUNTAIN_ROOMS | ICE_CAVE_ROOMS) or room == 39:
                can_doublejump = dj_list.get("Double Jump - Mountain+", False)
            elif room in (CASTLE_ROOMS | DUNGEON_ROOMS | CLOCK_TOWER_ROOMS):
                can_doublejump = dj_list.get("Double Jump - Castle+", False)
            elif room in GENOS_ROOMS:
                can_doublejump = dj_list.get("Double Jump - Genos+", False)

        if can_doublejump:
            if not self.has_item("Double Jump"):
                self.give_item("Double Jump")
        else:
            if self.has_item("Double Jump"):
                self.remove_item("Double Jump")
            
                

    def xp_handler(self):
        
        room = self.get_room_id()

        current_xp = self.pm.read_float(self.xp_address)

        if room in FREEZE_XP and self.actual_xp == 0:
            self.actual_xp = current_xp
            self.actual_level = self.safe_read_int(self.current_level)

        if self.actual_xp > 0 and room not in FREEZE_XP:
            self.set_xp(self.actual_xp)
            self.set_level(self.actual_level)
            self.actual_xp = 0
            self.actual_level = 0

        if self.obtained_xp > current_xp and room not in FREEZE_XP:
            self.set_xp(self.obtained_xp)

    def gold_handler(self):

        # Magic Wallet set Gold
        current_gold = self.get_gold()
        gold = 50
        if self.magic_wallet_count > 0:
            gold = 800
        if self.magic_wallet_count > 1:
            gold = 3500
        if self.magic_wallet_count > 2:
            gold = 16000
        if self.magic_wallet_count > 3:
            gold = 24000
        if self.magic_wallet_count > 4:
            gold = 60000
        if self.magic_wallet_count > 5:
            gold = 999999
            
        if current_gold is not gold:
            self.set_gold(gold)





    def health_handler(self):

        hp_table = {
            1: 60, 2: 65, 3: 71, 
            

        }

        base_health = 60
        bonus_health = float(self.obtained_katol * self.katol_amount)
        #hp_trap_hp = float(round((base_health + bonus_health) / 2) *-1)

        katol_addr = self.get_item_address("Katol Elixir")
        #print(f"[DEBUG] katol_addr: {hex(katol_addr)}, hp_addr: {hex(self.katol_hp_address)}")

        if katol_addr > 0:
            self.safe_write_int(katol_addr, self.obtained_katol)

        if self.katol_hp_address > 0:
            if "Health Trap" not in self.active_traps:
                self.pm.write_float(self.katol_hp_address, bonus_health)
            else:
                self.pm.write_float(self.katol_hp_address, hp_trap_hp)



## TRAPS
    def armless_trap(self, active: bool):
        self.armless = active

    def slippery_trap(self, active: bool):
        if active:
            self.pm.write_uchar(self.value_ice_addr, 0x3C)
        else:
            self.pm.write_uchar(self.value_ice_addr, 0x00)

    def health_trap(self, active: bool):
        self.half_health = active
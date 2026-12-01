from BaseClasses import Region, Location, MultiWorld
from .Locations import location_name_to_id

def has_enough_bosses(state, player, amount):
    bosses = [

        "Defeated Dularn", "Defeated Ellefale",
        "Defeated Chester 1", "Defeated Guilen",
        "Defeated Gyalva", "Defeated Istersiva",
        "Defeated Ligaty", "Defeated Gildias",
        "Defeated Faleon", "Defeated Zellfel",
        "Defeated Zirduros", "Defeated Chester 2",
        "Defeated Dularn 2", "Defeated Garland",

        ]
    
    return sum(state.has(boss, player) for boss in bosses) >= amount

def has_enough_statues(state, player, amount: int) -> bool:
    statues = [
        "Moonstar Statue",
        "Sunset Statue",
        "Darkness Statue",
        "Light Statue",
    ]
    return sum(state.has(statue, player) for statue in statues) >= amount

def create_regions(world: MultiWorld, player: int):

    # ======================
    # Create Regions
    # ======================
    menu            = Region("Menu", player, world)
    redmont         = Region("Redmont", player, world)
    quarry          = Region("Tigray Quarry", player, world)
    illburn         = Region("Illburn Ruins", player, world)
    illburn_right   = Region("Illburn Ruins - Right Side", player, world)
    lava            = Region("Zone of Lava", player, world)
    lava_lava       = Region("Zone of Lava - Lava Side", player, world)
    lava_right      = Region("Zone of Lava - Right Side", player, world)
    mine            = Region("Abandoned Mine", player, world)
    mine_deep       = Region("Abandoned Mine - Deep", player, world)
    mountain        = Region("Elderm Mountains", player, world)
    mountain_right  = Region("Eldern Mountains - Right", player, world)
    cave            = Region("Icebound Cave", player, world)
    cave_ice        = Region("Icebound Cave - Icy", player, world)
    castle          = Region("Valestein Castle", player, world)
    castle_west     = Region("Valestein Castle - West", player, world)
    dungeon         = Region("Dungeon", player, world)
    clock           = Region("Clock Tower", player, world)
    genos           = Region("Genos Island", player, world)
    shrine          = Region("Dark Shrine", player, world)

    options = world.worlds[player].options
    bosses_required = options.bosses_required.value
    statues_required = options.statues_required.value
    room_sanity = options.room_sanity.value
    print(f"[DEBUG] Room Sanity Value: {room_sanity}")

    # ======================
    # Redmont Locations
    # ======================
    redmont_locations = [

        "Redmont - Return Bob's Pendant",
        "Redmont - Give Hugo a Berm Leaves",
        #"Redmont - Give Randolph the Jade Ring",
        #"Redmont - Sell the Jade Ring to Cynthia",
        #"Redmont - Give Adonis the Lotus Hammer",
        "Redmont - Buy Long Sword",
        "Redmont - Buy Banded Slayer",
        "Redmont - Buy Large Shield",
        "Redmont - Buy Banded Shield", 
        "Redmont - Buy Chain Mail",
        "Redmont - Buy Plate Mail",
        "Redmont - Buy Banded Mail",
        "Redmont - Buy Illusion Mirror",
        "Redmont - Buy Amulet",
        "Redmont - Buy Katol Elixir",
        "Redmont - Buy Spirit Necklace",
        "Overworld - Pot by the Dock",

    ]

    # Room Sanity
    if room_sanity == 1:
        redmont_locations.extend([
            
            "(ROOM) Redmont - Store #24",
            "(ROOM) Redmont - Street #34",
            "(ROOM) Redmont - Inn #20",
            "(ROOM) Redmont - Inn room 1 #21",
            "(ROOM) Redmont - Inn room 2 #22",
            "(ROOM) Redmont - Aida's House #28",
            "(ROOM) Redmont - Church #30",
            "(ROOM) Redmont - Elena's House #29",
            "(ROOM) Redmont - Harold's House #32",
            "(ROOM) Redmont - Anya's House #31",
            "(ROOM) Redmont - Mayor's House #27",
            "(ROOM) Redmont - Mayor's Room 1 #25",
            "(ROOM) Redmont - Mayor's Room 2 #26",
            "(ROOM) Redmont - Save room #36",

            "(ROOM) Overworld - Outside Redmont #43",
            "(ROOM) Overworld - Towards Quarry #47",
            "(ROOM) Overworld - Outside Quarry #37",
            "(ROOM) Overworld - Towards Illburn #44",
            "(ROOM) Overworld - Outside Illburn #38",
            "(ROOM) Overworld - Towards Mountain #45",
            "(ROOM) Overworld - Outside Mountain #39",
            "(ROOM) Overworld - Towards Castle #46",
            "(ROOM) Overworld - Outside Castle #40",
            "(ROOM) Overworld - The Docks #41",

        ])



    for name in redmont_locations:
        redmont.locations.append(Location(player, name, location_name_to_id[name], redmont))

    # ======================
    # Tigray Quarry Locations
    # ======================
    quarry_locations = [

        "Quarry - Raval Ore x5 Chest",
        "Quarry - Raval Ore x8 Chest",
        #"Quarry - Open Storehouse Door",
        "Quarry - Defeat Dularn",
        "Quarry - Ignis Bracelet Chest",
        "Quarry - Defeat Ellefale",
        "Quarry - Torch Ruby Chest",
        "Quarry - Pot Above Stairs",
        "Quarry - Pot Under Stairs",
        "Quarry - Pot Room After Dewey",
        "Quarry - Pot Outside Ellefale",
        "Quarry - Bob's Pendant",
        "Quarry - Pot Bob's Pendant",
        "Quarry - Pot Outside Mine",
        "Quarry - Pot Main Room Double Jump",

    ]

    if room_sanity == 1:
        quarry_locations.extend([
            
            "(ROOM) Quarry - Entrance #53",
            "(ROOM) Quarry - Shaft #54",
            "(ROOM) Quarry - Storehouse Save room #55",
            "(ROOM) Quarry - Mine door #57",
            "(ROOM) Quarry - Room under Bob's pendant #58",
            "(ROOM) Quarry - Bob's pendant room #59",
            "(ROOM) Quarry - Storage with monsters #60",
            "(ROOM) Quarry - Storage without monsters #61",
            "(ROOM) Quarry - Decent room 1 #62",
            "(ROOM) Quarry - Decent room 2 #63",
            "(ROOM) Quarry - Room with Torch #64",
            "(ROOM) Quarry - Ellefale Save room #65",
            "(ROOM) Quarry - Ellefale Boss room #67",

        ])

    if room_sanity in (1, 2):
        quarry_locations.extend([

            "(ROOM) Quarry - Storehouse Dularn room #69",
            "(ROOM) Quarry - Storehouse Chest room #56",

        ])
    

    for name in quarry_locations:
        quarry.locations.append(Location(player, name, location_name_to_id[name], quarry))


    # ======================
    # Illburn Ruins Locations
    # ======================
    illburn_locations = [

        #"Illburn - Open Ruin Gate",
        "Illburn - Small Shield Chest",
        "Illburn - Raval Ore x6 Chest",
        "Illburn - Raval Ore x12 Chest",
        "Illburn - Pot Early Left",
        "Illburn - Pot Upper Room",
        "Illburn - Raval Ore x20 Chest",
        "Illburn - Pot Right",

    ]

    if room_sanity in (1, 2):
        illburn_locations.extend([

            "(ROOM) Illburn - Entrance #84",
            "(ROOM) Illburn - Standalone house #85",
            "(ROOM) Illburn - Road to ruins #97",
            "(ROOM) Illburn - Corridor with upper room #86",
            "(ROOM) Illburn - Upper room #87",
            "(ROOM) Illburn - Road to inner ruins #98",
            "(ROOM) Illburn - Corridor in inner ruins #88",
            "(ROOM) Illburn - First Trap room #89",
            "(ROOM) Illburn - Room with Red Chest #90",
            "(ROOM) Illburn - Room with 3 torches #91",

        ])

    for name in illburn_locations:
        illburn.locations.append(Location(player, name, location_name_to_id[name], illburn))

    illburn_right_locations = [

        "Illburn - Pot Katol Elixir Room",
        "Illburn - Katol Elixir Chest",
        "Illburn - Ruby Chest",
        "Illburn - Raval Ore x8 Chest",
        "Illburn - Spirit Cape Chest",
        "Illburn - Pot End",
        "Illburn - Pot End Up",
        "Illburn - Pot End Down 1",
        "Illburn - Pot End Down 2",
        "Illburn - Defeat Chester",

    ]

    if room_sanity in (1, 2):
        illburn_right_locations.extend([

            "(ROOM) Illburn - Corridor in inner ruins #92",
            "(ROOM) Illburn - Second Trap room #94",
            "(ROOM) Illburn - Torch wall room #93",
            "(ROOM) Illburn - Snakey Corridor #95",
            "(ROOM) Illburn - Outside with breakable wall #99",
            "(ROOM) Illburn - Behind Breakable wall #100",
            "(ROOM) Illburn - Corridor start of end #96",
            "(ROOM) Illburn - End with pot #101",
            "(ROOM) Illburn - Crossroads room end #102",
            "(ROOM) Illburn - End top room #103",
            "(ROOM) Illburn - End bottom room #104",
            "(ROOM) Illburn - Chester Boss room #108",
            "(ROOM) Illburn - Being Sparta kicked #105",

        ])

    for name in illburn_right_locations:
        illburn_right.locations.append(Location(player, name, location_name_to_id[name], illburn_right))    

    # ======================
    # Zone of Lava Locations
    # ======================
    lava_locations = [

        "Lava - Raval Ore x18 Chest",
        "Lava - Firewyrm's Amulet Chest",
        "Lava - Raval Ore x200 Chest", #terra
        "Lava - Pot Above Chasm",
        "Lava - Pot In Chasm",
        "Lava - Pot Mozgouz Room",
        "Lava - Pot Behind Rock Wall", #terra
        "Lava - Pot Right",

    ]

    if room_sanity in (1, 2, 3):
        lava_locations.extend([

        "(ROOM) Lava - Falling to Lava Zone #126",
        "(ROOM) Lava - Drop-Off save room #109",
        "(ROOM) Lava - First room #110",
        "(ROOM) Lava - Left above Firewyrm #111",
        "(ROOM) Lava - First lavafloor #112", 
        "(ROOM) Lava - Firewyrm pit #117",
        "(ROOM) Lava - Mozgouz room #118",
        "(ROOM) Lava - Room south #119",
        "(ROOM) Lava - Room with Breakable wall #122",
        "(ROOM) Lava - Behind Breakable wall #125", #terra
        "(ROOM) Lava - Right side area 1 #120",

        ])

    for name in lava_locations:
        lava.locations.append(Location(player, name, location_name_to_id[name], lava))

    lava_lava_locations = [

        "Lava - Broadsword Chest",
        "Lava - Pot Cliff Decend Top",
        "Lava - Pot Cliff Descend Bottom",
        "Lava - Emerald Chest",
        "Lava - Defeat Guilen",
        

    ]

    if room_sanity in (1, 2, 3):
        lava_lava_locations.extend([
            "(ROOM) Lava - Lava road to chest #113",
            "(ROOM) Lava - Descent lava area #114",
            "(ROOM) Lava - Saveroom lava area #115",
            "(ROOM) Lava - Guilen Boss room #128",
            #"(ROOM) Lava - Ventus Bracelet room #116",

        ])

    for name in lava_lava_locations:
        lava_lava.locations.append(Location(player, name, location_name_to_id[name], lava_lava))

    lava_right_locations = [

        ##After the ventus or doublejump side
        "Lava - Defeat Gyalva",
        "Lava - Pot Ledge", #doublejump
        "Lava - Katol Elixir Chest", #doublejump
        "Lava - Raval Ore x12 Chest",
    ]

    if room_sanity in (1, 2, 3):
        lava_right_locations.extend([

            "(ROOM) Lava - Room atop ledge #121", #Doubelejump
            "(ROOM) Lava - Save room with Brocia Serum #123",
            "(ROOM) Lava - Gyalva Boss room #130",
            "(ROOM) Lava - Room back to ruins #124",
            "(ROOM) Lava - Room in ruins with gap #106",

        ])

    for name in lava_right_locations:
        lava_right.locations.append(Location(player, name, location_name_to_id[name], lava_right))

    # ======================
    # Abandoned Mine Locations
    # ======================
    mine_locations = [

        "Mine - Pot First Shaft Top",
        "Mine - Pot First Shaft Right Room",    #ventus, dash + doublejump, 
        "Mine - Raval Ore x50 Chest", #ventus, dash + doublejump, 		
        "Mine - Pot First Shaft Bottom",

    ]

    if room_sanity in (1, 2, 3):
        mine_locations.extend([

            "(ROOM) Mine - First room #70",
            "(ROOM) Mine - Second room #71",
            "(ROOM) Mine - First Mine Shaft #72",
            "(ROOM) Mine - Story monument room #73",
            "(ROOM) Mine - Right of First Mine Shaft #74",

        ])

    for name in mine_locations:
        mine.locations.append(Location(player, name, location_name_to_id[name], mine))

    mine_deep_locations = [

        "Mine - Pot Top of Stairs",
        "Mine - Raval Ore x25 Chest",
        "Mine - Pot Behind Bottom Stairs",
        "Mine - Pot Cliff Ledge",
        "Mine - Raval Ore x40 Chest",

        "Mine - Emerald Chest", #ventus+dash+doublejump
        "Mine - Katol Elixir Chest", #ventus, dash+doublejump

        "Mine - Raval Ore x65 Chest", #ventus+doublejump
        "Mine - Raval Ore x200 Chest", #ventus + doublejump + terra  
        "Mine - Pot behind Rock",	#ventus + doublejump + terra
        "Mine - Defeat Istersiva", #ventus + doublejump

    ]

    if room_sanity in (1, 2, 3):
        mine_deep_locations.extend([

            "(ROOM) Mine - Room left of First Mine Shaft #75",
            "(ROOM) Mine - Room with pond #76",
            "(ROOM) Mine - Room with long gap to chest #77",
            "(ROOM) Mine - Room under long gap #78",
            "(ROOM) Mine - Second Mine Shaft #79",
            "(ROOM) Mine - Cliff parkour #80",
            "(ROOM) Mine - Istersiva Save room #81",
            "(ROOM) Mine - Istersiva Boss room #83",

        ])

    for name in mine_deep_locations:
        mine_deep.locations.append(Location(player, name, location_name_to_id[name], mine_deep))

    # ======================
    # Eldermn Mountains Locations
    # ======================
    
    mountain_locations = [

        "Mountain - Pot After Drop",
        "Mountain - Pot Before Cave",
        "Mountain - Pot After Drop In Cave",
        "Mountain - Raval Ore x90 Chest",
        "Mountain - Raval Ore x50 Chest",
        "Mountain - Raval Ore x70 Chest",
        "Mountain - Raval Ore x40 Chest",
        "Mountain - Berm Leaves 1",
        "Mountain - Berm Leaves 2",
        "Mountain - Berm Leaves 3", #terra_or_ignis
        "Mountain - Pot Secret Cliffside",
        "Mountain - Defeat Ligaty", 
        "Mountain - Berm Leaves 4",

        "Mountain - Pot Before Ice Cave",
        "Mountain - Katol Elixir Chest", #dash or ventus
        "Cave - Pot 1 Ice Room",
        "Cave - Pot 2 Ice Room",
        "Cave - Pot before Ice Room",

    ]

    if room_sanity in (1, 2):
        mountain_locations.extend([

            "(ROOM) Mountain - Start of Mountain #131",
            "(ROOM) Mountain - Second room #132",
            "(ROOM) Mountain - Before first Cave #133",
            "(ROOM) Mountain - First Cave entrance #143",
            "(ROOM) Mountain - First Cave first room #144",
            "(ROOM) Mountain - First Cave ice room #145",
            "(ROOM) Mountain - First Cave second room #146",
            "(ROOM) Mountain - After First Cave #134",
            "(ROOM) Mountain - Climb to Ligaty #135",
            "(ROOM) Mountain - Ligaty Save room #136",
            "(ROOM) Mountain - Ligaty Boss room #142",

        ])

    for name in mountain_locations:
        mountain.locations.append(Location(player, name, location_name_to_id[name], mountain))


    mountain_right_locations = [

        "Mountain - Defeat Ligaty", 
        "Mountain - Berm Leaves 4",

        "Mountain - Pot Before Ice Cave",
        "Mountain - Katol Elixir Chest", #dash or ventus
        "Cave - Pot 1 Ice Room",
        "Cave - Pot 2 Ice Room",
        "Cave - Pot before Ice Room",

    ]

    if room_sanity in (1, 2):
        mountain_right_locations.extend([

            "(ROOM) Mountain - Path after Boss #137",
            "(ROOM) Mountain - Outside Cabin #138",
            "(ROOM) Mountain - Berhardt's Cabin #33",
            "(ROOM) Mountain - Path after Cabin #139",
            "(ROOM) Mountain - Outside Icebound Cave #140",

        ])

    if room_sanity in (1, 2, 3):
        mountain_right_locations.extend([

            "(ROOM) Cave - Entrance #147",
            "(ROOM) Cave - Large gap room #148",
            "(ROOM) Cave - Ice room under gap #149",
            "(ROOM) Cave - Road back to Large gap room #150",

        ])

    for name in mountain_right_locations:
        mountain_right.locations.append(Location(player, name, location_name_to_id[name], mountain_right))

    # ======================
    # Icebound Cave Locations
    # ======================
    cave_locations = [

        "Cave - Topaz Chest",
        "Cave - Stone Shoes Chest",
    
    ]

    if room_sanity in (1, 2, 3):
        cave_locations.extend([

            "(ROOM) Cave - Ice Parkour #151",
            "(ROOM) Cave - Ice room under Parkour #152",
            "(ROOM) Cave - Stone Shoes Chest #153",

        ])

    for name in cave_locations:
        cave.locations.append(Location(player, name, location_name_to_id[name], cave))

    cave_ice_locations = [

        "Cave - Pot Ice Platform",
        "Cave - Raval Ore x120 Chest",
        "Cave - Raval Ore x140 Chest", #stoneshoes
        "Cave - Pot 1 Past Shoes", #stoneshoes
        "Cave - Pot 2 Past Shoes", #stoneshoes
        "Cave - Raval Ore x140 Chest 2", #stoneshoes
        "Cave - Pot Behind Ice", #stoneshoes
        "Cave - Katol Elixir Chest", #stoneshoes
        "Cave - Defeat Gildias", #stoneshoes

    ]

    if room_sanity in (1, 2, 3):
        cave_ice_locations.extend([

        "(ROOM) Cave - Cave after Parkour #154",
        "(ROOM) Cave - Large room #155",
        "(ROOM) Cave - Vertical cave room #156",
        "(ROOM) Cave - Gildias Save room #157",
        "(ROOM) Cave - Gildias Boss room #159",

        ])

    for name in cave_ice_locations:
        cave_ice.locations.append(Location(player, name, location_name_to_id[name], cave_ice))

    castle_locations = [

        "Castle - Raval Ore x200 Chest", #doublejump, ventus
        "Castle - Pot Parkour Room",	#ventus, doublejump, dash
        "Castle - Pot Under Parkour 1",	#doublejump, ventus
        "Castle - Pot Under Parkour 2",	#doublejump, ventus 
        "Castle - Battle Armor Chest",	#doublejump, ventus
        "Castle - Raval Ore x500 Chest",
        "Castle - Defeat Faleon",	    #doublejump, ventus, dash
        "Castle - Topaz Chest",	            #doublejump
        "Castle - Pot Top Of East Tower",   #doublejump, ventus, terra_jump

    ]

    if room_sanity in (1, 2):
        castle_locations.extend([

            "(ROOM) Castle - Entrance #160",
            "(ROOM) Castle - East wing entrance #161",
            "(ROOM) Castle - East Spear Hallway #162",
            "(ROOM) Castle - Ice bridge and balls #163",
            "(ROOM) Castle - East Tower base #164",
            "(ROOM) Castle - East Tower climb #165",
            "(ROOM) Castle - East Tower top #166",
            "(ROOM) Castle - East Tower top room #167",
            "(ROOM) Castle - East Stairs to Courtyard #168",
            "(ROOM) Castle - Parkour room #169",
            "(ROOM) Castle - East Tower Basement #170",
            "(ROOM) Castle - Faleon Save room #171",
            "(ROOM) Castle - Faleon Boss room #174",
            "(ROOM) Castle - Courtyard outside Chapel #202",
            "(ROOM) Castle - Chapel #189",

        ])

    for name in castle_locations:
        castle.locations.append(Location(player, name, location_name_to_id[name], castle))

    castle_west_locations = [

        "Castle - Raval Ore x250 Chest",    #dash_double + ventus
        "Castle - Raval Ore x320 Chest",    #terra + doublejump
        "Castle - Place Organ Pipe",        #Need Organ Pipe
        "Castle - Place Holy Cross",        #Need Holy Cross
        "Castle - Place Ivory Key",         #Need Ivory Key
        "Castle - Pot Boulder Room 1",		#stoneshoes
        "Castle - Pot Boulder Room 2",		#stoneshoes
        "Castle - Pot Lava Room",			#doublejump, ventus
        "Castle - Pot Room Top of West Tower",
        "Castle - Battle Shield Chest",		#doublejump + terra, ventus + terra
        "Castle - Raval Ore x380 Chest",	#Nightgem
        "Castle - Defeat Zellfel",			#Nightgem

    ]

    if room_sanity in (1, 2):
        castle_west_locations.extend([

        "(ROOM) Castle - West wing entrance #175",
        "(ROOM) Castle - West Spear hallway #176",
        "(ROOM) Castle - Slippery boulder room #177",
        "(ROOM) Castle - West Tower base #178",
        "(ROOM) Castle - West Tower climb #179",
        "(ROOM) Castle - West Tower top #180",
        "(ROOM) Castle - West Tower top room #181",
        "(ROOM) Castle - West Tower Basement #184",
        "(ROOM) Castle - Dark room #183",
        "(ROOM) Castle - Zellfel Save room #185",
        "(ROOM) Castle - Zellfel Boss room #188",
        "(ROOM) Castle - West Stairs to Courtyard #182",

        ])

    for name in castle_west_locations:
        castle_west.locations.append(Location(player, name, location_name_to_id[name], castle_west))

    dungeon_locations = [

        "Dungeon - Pot First Room Left",        #doublejump, ventus,
        "Dungeon - Pot Jump Area",              #doublejump, ventus,
        "Dungeon - Battle Saber Chest",         #ventus, #doublejump + terra_jump1
        "Dungeon - Pot First Room Stairs",      #ventus, #doublejump + terra_jump1
        "Dungeon - Defeat Zirduros",
        #"Clock - Open Clock Tower Door",        #clock_key
        "Clock - Ruby Chest",                   #doublejump + clock_key + ventus, clock_key + doublejump + ignis

        ]

    if room_sanity in (1, 2, 3):
        dungeon_locations.extend([

            "(ROOM) Dungeon - Entrance #190",
            "(ROOM) Dungeon - Bigger room #191",
            "(ROOM) Dungeon - parkour room #192",
            "(ROOM) Dungeon - Zirduros Save room #193",
            "(ROOM) Dungeon - Zirduros Boss room #196",
            "(ROOM) Dungeon - Prisoner room #194",
            "(ROOM) Dungeon - Outside Clock Tower #197",
            "(ROOM) Clock - Moonstar Statue room #198",

        ])
    
    for name in dungeon_locations:
        dungeon.locations.append(Location(player, name, location_name_to_id[name], dungeon))

    clock_locations = [

        "Clock - Raval Ore x350 Chest",
        "Clock - Pot Sunset Room",
        "Clock - Pot Darkness Room",
        "Clock - Pot Light Room",
        "Clock - Pot Room After Climb",
        "Castle - Defeat Chester",

        ]

    if room_sanity in (1, 2, 3):
        clock_locations.extend([

        
        "(ROOM) Clock - Sunset Statue room #199",
        "(ROOM) Clock - Darkness Statue room #201",
        "(ROOM) Clock - Light Statue room #202",
        "(ROOM) Clock - Top of Clock Tower #203",
        "(ROOM) Clock - Chester2 Boss Save room #204",
        "(ROOM) Clock - Chester2 Boss room #206",
        "(ROOM) Clock - Top of Castle #208",


        ])
    
    for name in clock_locations:
        clock.locations.append(Location(player, name, location_name_to_id[name], clock))

    genos_locations = [

        "Genos - Defeat Dularn",

    ]

    if room_sanity in (1, 2, 3):
        genos_locations.extend([

            "(ROOM) Genos - On the Boat #211",
            "(ROOM) Genos - Dularn2 Save room #209",
            "(ROOM) Genos - Dularn2 Boss room #213",
            "(ROOM) Genos - Huge multiscreen room #214",

        ])

    for name in genos_locations:
        genos.locations.append(Location(player, name, location_name_to_id[name], genos))

    shrine_locations = [

        "Genos - Raval Ore x750 Chest",
        "Genos - Emerald Chest",
        "Genos - Lotus Hammer Chest",
        "Genos - Topaz Chest",
        "Genos - Raval Ore x720 Chest",
        "Genos - Silver Chimes Chest",
        "Genos - Raval Ore x640 Chest",
        "Genos - Raval Armor Chest",
        "Genos - Raval Ore x960 Chest",
        "Genos - Pot by Square Hole",
        "Genos - Defeat Garland",
        #"Genos - Defeat Galbanan",

    ]

    if room_sanity in (1, 2, 3):
        shrine_locations.extend([

            "(ROOM) Genos - Dark Shrine Second room #215",
            "(ROOM) Genos - Room with drop #216",
            "(ROOM) Genos - Side room #217",
            "(ROOM) Genos - Room under drop #218",
            "(ROOM) Genos - Deeper into Shrine #219",
            "(ROOM) Genos - Room with drop to Final Boss #220",
            "(ROOM) Genos - Final Save room #224",
            "(ROOM) Genos - Garland Boss room #226",
            "(ROOM) Genos - Elevator to Galbalan #227",
            "(ROOM) Genos - Galbalan Boss room #228",
            "(ROOM) Genos - Galbalan Boss Battle #229",

        ])

    for name in shrine_locations:
        shrine.locations.append(Location(player, name, location_name_to_id[name], shrine))      


    # ======================
    # Region Connections
    # ======================

    rules = {
        "ignis":            lambda state: (state.has("Ignis Bracelet", player) or state.has("Progressive Ignis", player)),
        "ventus":           lambda state: (state.has("Ventus Bracelet", player) or state.has("Progressive Ventus", player)),
        "ventus2":          lambda state: (state.has("Ventus Bracelet", player) and state.has("Emerald", player, 1)) or state.has("Progressive Ventus", player, 2),
        "terra":            lambda state: (state.has("Terra Bracelet", player) or state.has("Progressive Terra", player)),
        "storehouse_key":   lambda state: (state.has("Storehouse Key", player) or state.has("Keyring", player)),
        "ruins_key":        lambda state: (state.has("Ruins Key", player) or state.has("Keyring", player)),
        "clock_key":        lambda state: (state.has("Clock Tower Key", player) or state.has("Keyring", player)),
        "ventus_ignis":     lambda state: (state.has("Ventus Bracelet", player) or state.has("Progressive Ventus", player)) and (state.has("Ignis Bracelet", player) or state.has("Progressive Ignis", player)),
        "ventus_or_ignis":  lambda state: (state.has("Ventus Bracelet", player) or state.has("Progressive Ventus", player)) or (state.has("Ignis Bracelet", player) or state.has("Progressive Ignis", player)),
        "terra_or_ignis":   lambda state: (state.has("Terra Bracelet", player) or state.has("Progressive Terra", player)) or (state.has("Ignis Bracelet", player) or state.has("Progressive Ignis", player)),
        "terra_jump":       lambda state: (state.has("Terra Bracelet", player) and state.has("Topaz", player)) or (state.has("Progressive Terra", player, 2)),
        "terra_jump2":      lambda state: (state.has("Terra Bracelet", player) and state.has("Topaz", player, 2)) or (state.has("Progressive Terra", player, 3)),
        "nightfire_gem":    lambda state: state.has("Nightfire Gem", player),
        "bob":              lambda state: state.has("Bob's Pendant", player),
        "berm":             lambda state: state.has("Berm Leaves", player),
        "jade":             lambda state: state.has("Jade Ring", player),
        "lotus":            lambda state: state.has("Lotus Hammer", player),
        "pipe":             lambda state: state.has("Organ Pipe", player),
        "cross":            lambda state: state.has("Holy Cross", player),
        "ivory":            lambda state: state.has("Ivory Key", player),
        "firewyrm":         lambda state: state.has("Firewyrm's Amulet", player),
        "stoneshoes":       lambda state: state.has("Stone Shoes", player),
        "dash":             lambda state: state.has("Dash", player),
        "dash_or_ventus":   lambda state: state.has("Dash", player) or (state.has("Ventus Bracelet", player) or state.has("Progressive Ventus", player)),
        "dash_doublejump":  lambda state: state.has("Dash", player) and state.has("Double Jump", player),
        "all_statues":      lambda state: state.has("Moonstar Statue", player) and state.has("Sunset Statue", player) and state.has("Darkness Statue", player) and state.has("Light Statue", player),
        "all_organ":        lambda state: state.has("Organ Pipe", player) and state.has("Ivory Key", player) and state.has("Holy Cross", player),
        "prog_sword1":      lambda state: state.has("Progressive Sword", player, 1),
        "prog_sword2":      lambda state: state.has("Progressive Sword", player, 2),
        "prog_sword3":      lambda state: state.has("Progressive Sword", player, 3),
        "prog_sword4":      lambda state: state.has("Progressive Sword", player, 4),
        "prog_sword5":      lambda state: state.has("Progressive Sword", player, 5),
        "chester1":         lambda state: state.has("Defeated Chester 1", player),
        "gyalva":           lambda state: state.has("Defeated Gyalva", player),
        "faleon":           lambda state: state.has("Defeated Faleon", player),
        "wallet1":          lambda state: state.has("Magic Wallet", player, 1),
        "wallet2":          lambda state: state.has("Magic Wallet", player, 2),
        "wallet3":          lambda state: state.has("Magic Wallet", player, 3),
        "wallet4":          lambda state: state.has("Magic Wallet", player, 4),
        "wallet5":          lambda state: state.has("Magic Wallet", player, 5),

        "doublejump":       lambda state: state.has("Double Jump", player),
        "dj_quarry+":       lambda state: (state.has("Double Jump", player) or state.has("Double Jump - Quarry+", player)),
        "dj_illburn+":      lambda state: (state.has("Double Jump", player) or state.has("Double Jump - Illburn+", player)),
        "dj_mountain+":     lambda state: (state.has("Double Jump", player) or state.has("Double Jump - Mountain+", player)),
        "dj_castle+":       lambda state: (state.has("Double Jump", player) or state.has("Double Jump - Castle+", player)),
        "dj_genos+":        lambda state: (state.has("Double Jump", player) or state.has("Double Jump - Genos+", player)),

    }

    location_rules = {
        ## --- redmont --- ## 
        "Redmont - Buy Long Sword":         rules["wallet1"],     # 800 Gold
        "Redmont - Buy Large Shield":       rules["wallet2"],     # 2800 Gold
        "Redmont - Buy Chain Mail":         rules["wallet1"],     # 650 Gold
        "Redmont - Buy Plate Mail":         rules["wallet2"],     # 3500 Gold

        "Redmont - Buy Banded Slayer":      rules["wallet4"],     # 24000 Gold
        "Redmont - Buy Banded Shield":      rules["wallet3"],     # 16000 Gold
        "Redmont - Buy Banded Mail":        rules["wallet4"],     # 18000 Gold
        "Redmont - Buy Katol Elixir":       rules["wallet3"],     # 10000 Gold
        "Redmont - Buy Spirit Necklace":    rules["wallet5"],     # 60000 Gold

        "Redmont - Return Bob's Pendant": rules["bob"],
        "Redmont - Give Hugo a Berm Leaves": rules["berm"],
        #"Redmont - Give Randolph the Jade Ring": rules["jade"],
        #"Redmont - Sell the Jade Ring to Cynthia": rules["jade"],
        #"Redmont - Give Adonis the Lotus Hammer": rules["lotus"],

        ## --- quarry --- ## 
        "Quarry - Bob's Pendant":           lambda state: rules["ventus"](state) or
                                                             rules["dj_quarry+"](state), 
        "Quarry - Pot Bob's Pendant":         lambda state: rules["ventus"](state) or
                                                             rules["dj_quarry+"](state),                                                       
        "Quarry - Pot Main Room Double Jump": rules["dj_quarry+"],
        #"Quarry - Open Storehouse Door": rules["storehouse_key"],
        "Quarry - Defeat Dularn": rules["storehouse_key"],
        "Quarry - Ignis Bracelet Chest": rules["storehouse_key"],
        "Quarry - Defeat Ellefale": rules["ignis"],
        "Quarry - Torch Ruby Chest": rules["ignis"],
        
        "Quarry - Raval Ore x8 Chest": lambda state: rules["ventus"](state) or
                                                      rules["dj_quarry+"](state) or
                                                      rules["terra_jump"](state),

        ## --- illburn --- ## 
        "Illburn - Raval Ore x20 Chest": lambda state: rules["ventus_ignis"](state) or rules["dj_illburn+"](state)
                                                or (rules["terra_jump2"](state) and rules["ignis"](state)),
        "Illburn - Pot Upper Room": lambda state: rules["ventus_ignis"](state) or rules["dj_illburn+"](state)
                                                or (rules["terra_jump2"](state) and rules["ignis"](state)),

        ## --- illburn_right --- ## 
        "Illburn - Raval Ore x8 Chest": rules["ignis"],
        "Illburn - Spirit Cape Chest": rules["terra"],

        ### --- lava --- ###
        "Lava - Raval Ore x200 Chest": rules["terra"],
        "Lava - Pot Behind Rock Wall": rules["terra"],
        "Lava - Pot Right": lambda state: rules["ventus"](state) or
                                        rules["dj_illburn+"](state) or
                                        rules["ignis"](state),
        "Lava - Emerald Chest": rules["ventus"],


        ### --- lava_lava--- ###
        "Lava - Defeat Guilen": lambda state: rules["ventus"](state) and
                                        rules["prog_sword2"](state),

        ### --- lava_right--- ###

        "Lava - Raval Ore x12 Chest": rules["gyalva"],
        "Lava - Defeat Gyalva": rules["prog_sword2"],
        "Lava - Pot Ledge": rules["dj_illburn+"],
        "Lava - Katol Elixir Chest": rules["dj_illburn+"],

        ## --- mine --- ## 
        "Mine - Pot First Shaft Right Room": lambda state: rules["ventus"](state) or
                                                            (rules["dash"](state) and rules["dj_quarry+"](state)),
        "Mine - Raval Ore x50 Chest": lambda state: rules["ventus"](state) or
                                                     (rules["dash"](state) and rules["dj_quarry+"](state)),
                                                     			

        ## --- mine_deep--- ## 
        "Mine - Emerald Chest": lambda state: (rules["ventus"](state) and rules["dash"](state) and rules["dj_quarry+"](state))
                                                or rules["ventus2"](state),
        "Mine - Katol Elixir Chest": lambda state: rules["ventus"](state) or (rules["dash"](state) and rules["dj_quarry+"](state)),
        "Mine - Raval Ore x65 Chest": lambda state: rules["ventus"](state) and rules["dj_quarry+"](state),

        ## --- mine_deepest --- ### ventus
        "Mine - Raval Ore x200 Chest": lambda state: rules["ventus"](state) and rules["dj_quarry+"](state)
                                                     and rules["terra"](state),       
        "Mine - Pot behind Rock": lambda state: rules["ventus"](state) and rules["dj_quarry+"](state)
                                                     and rules["terra"](state),
        "Mine - Defeat Istersiva": lambda state: rules["ventus"](state) and
                                                     rules["dj_quarry+"](state) and
                                                     rules["prog_sword2"](state),


        "Cave - Defeat Gildias":   rules["prog_sword3"],
        "Dungeon - Defeat Zirduros": rules["prog_sword4"],
        "Castle - Defeat Chester": rules["prog_sword3"],

        ## Mountain + Cave ## 
        "Mountain - Berm Leaves 3": rules["terra_or_ignis"],
        "Mountain - Katol Elixir Chest": rules["dash_or_ventus"],

        "Castle - Raval Ore x200 Chest": lambda state: rules["dj_castle+"](state) or ### Check logic, (or terra) makes no sense
                                        	rules["ventus"](state) or
                                            rules["terra"](state),

        ### --- castle_parkour --- ###
        "Castle - Pot Parkour Room":    lambda state: (rules["ventus"](state) or
                                                       rules["dj_castle+"](state) or
                                                        rules["dash"](state)),
        "Castle - Defeat Faleon":       lambda state: (rules["dj_castle+"](state) or
                                                        rules["ventus"](state) or
                                                        rules["dash"](state))
                                                        and
                                                        (rules["ignis"](state) and
                                                         rules["ventus"](state) and
                                                         rules["terra"](state) and
                                                         rules["prog_sword3"](state)),

        ### --- castle --- ###
        "Castle - Pot Room Top of West Tower": lambda state: rules["dj_castle+"](state) or
                                        	             rules["ventus"](state),
        "Castle - Pot Under Parkour 1": lambda state: rules["dj_castle+"](state) or
                                                        rules["ventus"](state),
        "Castle - Pot Under Parkour 2": lambda state: rules["dj_castle+"](state) or
                                                        rules["ventus"](state),
        "Castle - Battle Armor Chest":  lambda state: rules["dj_castle+"](state) or
                                                        rules["ventus"](state),
        "Castle - Raval Ore x500 Chest": lambda state: (rules["dj_castle+"](state) and rules["ventus"](state)) or (rules["ventus2"](state)),
        "Castle - Topaz Chest": rules["dj_castle+"],
        "Castle - Pot Top Of East Tower":   lambda state: rules["dj_castle+"](state) or
                                                        rules["ventus"](state) or
                                                        rules["terra_jump"](state),
        "Castle - Raval Ore x250 Chest":    lambda state: rules["dash"](state) and rules["dj_quarry+"](state) and
                                                        rules["ventus"](state),

        "Castle - Place Organ Pipe": rules["pipe"],    
        "Castle - Place Holy Cross": rules["cross"],    
        "Castle - Place Ivory Key": rules["ivory"], 
        
        ### --- castle_west --- ###

        "Castle - Raval Ore x320 Chest":    lambda state: rules["dj_castle+"](state) and
                                                        rules["terra"](state),
     
        "Castle - Pot Boulder Room 1": rules["stoneshoes"],		
        "Castle - Pot Boulder Room 2": rules["stoneshoes"],			
        "Castle - Pot Lava Room":           lambda state: rules["dj_castle+"](state) or
                                                        rules["ventus"](state),
        "Castle - Battle Shield Chest":     lambda state: (rules["dj_castle+"](state) and rules["terra"](state)) or
                                                          (rules["ventus"](state) and rules["terra"](state)),
        "Castle - Raval Ore x380 Chest":  rules["nightfire_gem"],
        "Castle - Defeat Zellfel":	lambda state: rules["nightfire_gem"](state) and rules["prog_sword4"](state),

        "Dungeon - Pot First Room Left": lambda state: rules["dj_castle+"](state) or rules["ventus"](state),        #doublejump, ventus,
        "Dungeon - Pot Jump Area":       lambda state: rules["dj_castle+"](state) or rules["ventus"](state),              #doublejump, ventus,
        "Dungeon - Battle Saber Chest":  lambda state: (rules["ventus"](state)) or
                                                        (rules["dj_castle+"](state) and rules["terra_jump"](state)),         #ventus, #doublejump + terra_jump1
        "Dungeon - Pot First Room Stairs":  lambda state: (rules["ventus"](state)) or
                                                        (rules["dj_castle+"](state) and rules["terra_jump"](state)), 

        #"Clock - Open Clock Tower Door": rules["clock_key"],       #clock_key
        "Clock - Ruby Chest":               lambda state: (rules["dj_castle+"](state) and rules["clock_key"](state) and rules["ventus"](state)) or
                                                    (rules["clock_key"](state) and rules["dj_castle+"](state) and rules["ignis"](state)),

        "Genos - Defeat Garland": lambda state:  (rules["prog_sword5"](state) and
                                                  rules["terra"](state) and
                                                  rules["ignis"](state)), #Ignis is actually for Galbalan
        #"Genos - Defeat Galbanan":     rules["ignis"],

    }  

    ### ROOM SANITY

    if room_sanity > 0:

        if room_sanity in (1, 2):

            location_rules.update({

            "(ROOM) Quarry - Storehouse Dularn room #69": rules["storehouse_key"],
            "(ROOM) Quarry - Storehouse Chest room #56": rules["storehouse_key"],
            "(ROOM) Illburn - Upper room #87": lambda state: rules["ventus_ignis"](state) or rules["dj_illburn+"](state)
                                                                        or (rules["terra_jump2"](state) and rules["ignis"](state)),
                                                                     
            "(ROOM) Illburn - Behind Breakable wall #100": rules["terra"],

            "(ROOM) Castle - Faleon Save room #171": lambda state: (rules["dj_castle+"](state) or
                                                        rules["ventus"](state) or
                                                        rules["dash"](state)),
            "(ROOM) Castle - Faleon Boss room #174": lambda state: (rules["dj_castle+"](state) or
                                                        rules["ventus"](state) or
                                                        rules["dash"](state)),
            "(ROOM) Castle - East Tower top #166":   lambda state: rules["dj_castle+"](state) or
                                                        rules["ventus"](state) or
                                                        rules["terra_jump"](state),
            "(ROOM) Castle - East Tower top room #167": rules["ventus"],

            "(ROOM) Castle - West Tower top #180": lambda state: rules["dj_castle+"](state) or
                                        	             rules["ventus"](state),
            "(ROOM) Castle - West Tower top room #181": lambda state: rules["dj_castle+"](state) or
                                        	             rules["ventus"](state),
            "(ROOM) Castle - Zellfel Save room #185": rules["nightfire_gem"],
            "(ROOM) Castle - Zellfel Boss room #188": rules["nightfire_gem"],

            })

        if room_sanity in (1, 2, 3):

            location_rules.update({
                
                "(ROOM) Lava - Behind Breakable wall #125": rules["terra"],
                "(ROOM) Lava - Room atop ledge #121": rules["dj_illburn+"], #Doubelejump
                "(ROOM) Mine - Right of First Mine Shaft #74": lambda state: rules["ventus"](state) or
                                                                (rules["dash"](state) and rules["dj_quarry+"](state)),
                "(ROOM) Mine - Cliff parkour #80": lambda state: rules["ventus"](state) and rules["dj_quarry+"](state),
                "(ROOM) Mine - Istersiva Save room #81": lambda state: rules["ventus"](state) and rules["dj_quarry+"](state),
                "(ROOM) Mine - Istersiva Boos room #83": lambda state: rules["ventus"](state) and rules["dj_quarry+"](state),
                

                "(ROOM) Clock - Moonstar Statue room #198": rules["clock_key"],
                "(ROOM) Genos - Elevator to Galbalan #227": lambda state:  rules["prog_sword5"](state) and
                                                                rules["terra"](state),
                "(ROOM) Genos - Galbalan Boss room #228":   lambda state:  rules["prog_sword5"](state) and
                                                                rules["terra"](state),
                "(ROOM) Genos - Galbalan Boss Battle #229": lambda state:  rules["prog_sword5"](state) and
                                                                rules["terra"](state),

            })

    for region in [redmont, quarry, illburn, illburn_right, lava, lava_lava, lava_right, mine, mine_deep, mountain, mountain_right, cave, cave_ice, castle, castle_west, dungeon, clock, genos, shrine]:
        for location in region.locations:
            if location.name in location_rules:
                location.access_rule = location_rules[location.name]

    menu.connect(redmont)

    redmont.connect(quarry)
    quarry.connect(mine, rule=rules["nightfire_gem"])
    mine.connect(mine_deep, rule=rules["dj_quarry+"])

    redmont.connect(illburn, rule=rules["ruins_key"])
    illburn.connect(illburn_right, rule=lambda state: rules["ventus"](state) or
                    rules["ignis"](state) or
                    rules["dj_illburn+"](state))
    illburn_right.connect(lava, rule=rules["prog_sword1"])
    lava.connect(lava_lava, rule=rules["firewyrm"])
    lava.connect(lava_right, rule=lambda state: (rules["ventus"](state) or
                                            rules["dj_illburn+"](state)))
    
    redmont.connect(mountain, rule=rules["dj_mountain+"])
    mountain.connect(mountain_right, rule=rules["prog_sword3"])
    mountain_right.connect(cave, rule=rules["terra"])
    cave.connect(cave_ice, rule=rules["stoneshoes"])

    redmont.connect(castle, rule=lambda state: has_enough_statues(state, player, statues_required))
    castle.connect(dungeon, rule=lambda state: rules["all_organ"](state))
    castle.connect(castle_west, rule=rules["faleon"])
    dungeon.connect(clock, rule=lambda state: (rules["clock_key"](state) and
                                                    rules["ignis"](state) and
                                                    rules["dj_castle+"](state)))
    
    redmont.connect(genos, rule=lambda state: has_enough_bosses(state, player, bosses_required))
    genos.connect(shrine, rule=lambda state: (rules["dj_genos+"](state) and rules["ventus"](state)))

    # ======================
    # Register regions
    # ======================

    world.regions += [menu, redmont, quarry, illburn, illburn_right, lava, lava_lava, lava_right, mine, mine_deep, mountain, mountain_right, cave, cave_ice, castle, castle_west, dungeon, clock, genos, shrine]
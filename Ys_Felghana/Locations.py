from BaseClasses import Location


# Item ID starting point (you can change this later)
BASE_ID = 86000

location_names = [

    ### Redmont ###
    "Redmont - Return Bob's Pendant",                   #"Redmont - Return Bob's Pendant to Aida",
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

    ### Tigray Quarry ###
    "Quarry - Raval Ore x5 Chest",                      #"Quarry - Chest early Quarry (Raval x5)"
    "Quarry - Raval Ore x8 Chest",                      #"Quarry - Chest over bridge gap (Raval x8)"
    #"Quarry - Open Storehouse Door",   
    "Quarry - Defeat Dularn",
    "Quarry - Ignis Bracelet Chest",                   #"Quarry - Chest in Storehouse (Ignis Bracelet)"
    "Quarry - Defeat Ellefale",
    #"Quarry - Moonstar Statue",
    "Quarry - Torch Ruby Chest",                       #"Quarry - Chest light torch (Ruby)"
    "Quarry - Pot Above Stairs",
    "Quarry - Pot Under Stairs",
    "Quarry - Pot Room After Dewey",
    "Quarry - Pot Outside Ellefale",
    "Quarry - Bob's Pendant",
    "Quarry - Pot Bob's Pendant",                      #"Quarry - Pot by Bob's Pendant",
    "Quarry - Pot Outside Mine",                       #"Quarry - Pot by Mine door",
    "Quarry - Pot Main Room Double Jump",              #"Quarry - Pot top of Shaft"

    ### Illburn Ruins ###
    #"Illburn - Open Ruin Gate",
    "Illburn - Small Shield Chest",
    "Illburn - Raval Ore x6 Chest",
    "Illburn - Raval Ore x12 Chest",
    "Illburn - Katol Elixir Chest",
    "Illburn - Ruby Chest",
    "Illburn - Raval Ore x8 Chest",
    "Illburn - Spirit Cape Chest",
    "Illburn - Raval Ore x20 Chest",
    "Illburn - Pot Early Left",
    "Illburn - Pot Upper Room",
    "Illburn - Pot Right",
    "Illburn - Pot Katol Elixir Room",
    "Illburn - Pot End",
    "Illburn - Pot End Up",
    "Illburn - Pot End Down 1",
    "Illburn - Pot End Down 2",
    "Illburn - Defeat Chester",

    ### Zone of Lava ###
    "Lava - Raval Ore x18 Chest",
    "Lava - Pot Above Chasm",
    "Lava - Pot In Chasm",
    "Lava - Pot Mozgouz Room",
    "Lava - Pot Behind Rock Wall",
    "Lava - Firewyrm's Amulet Chest",
    "Lava - Broadsword Chest",
    "Lava - Raval Ore x200 Chest",
    "Lava - Pot Right",
    "Lava - Pot Cliff Decend Top",
    "Lava - Pot Cliff Descend Bottom",
    "Lava - Emerald Chest",
    "Lava - Pot Ledge",
    "Lava - Katol Elixir Chest",
    "Lava - Defeat Guilen",
    "Lava - Defeat Gyalva",
    "Lava - Raval Ore x12 Chest",

    ### Abandoned Mine ###
    "Mine - Pot First Shaft Top",
    "Mine - Pot First Shaft Right Room",    #ventus, dash + doublejump, 
    "Mine - Raval Ore x50 Chest", #ventus, dash + doublejump, 		
    "Mine - Pot First Shaft Bottom",
    "Mine - Pot Top of Stairs",
    "Mine - Raval Ore x25 Chest",		
    "Mine - Emerald Chest", #ventus+dash+doublejump
    "Mine - Pot Behind Bottom Stairs",
    "Mine - Pot Cliff Ledge", #doublejump
    "Mine - Raval Ore x40 Chest", #doublejump
    "Mine - Katol Elixir Chest", #ventus, dash+doublejump

    "Mine - Raval Ore x65 Chest", #ventus+doublejump
    "Mine - Raval Ore x200 Chest", #ventus + doublejump + terra        
    "Mine - Pot behind Rock",	#ventus + doublejump + terra
    "Mine - Defeat Istersiva", #ventus + doublejump

    ### Elderm Mountains ###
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

    ### Icebound Cave ###
    "Cave - Topaz Chest",
    "Cave - Stone Shoes Chest",

    "Cave - Pot Ice Platform",
    "Cave - Raval Ore x140 Chest",
    "Cave - Pot 1 Past Shoes",
    "Cave - Pot 2 Past Shoes",
    "Cave - Raval Ore x120 Chest",
    "Cave - Raval Ore x140 Chest 2",
    "Cave - Pot Behind Ice",
    "Cave - Katol Elixir Chest",
    "Cave - Defeat Gildias",

    ### Valestein Castle ###
    "Castle - Raval Ore x200 Chest",	        #doublejump, ventus
    "Castle - Pot Parkour Room",	#ventus, doublejump, dash
    "Castle - Pot Under Parkour 1",	#doublejump, ventus
    "Castle - Pot Under Parkour 2",	#doublejump, ventus 
    "Castle - Battle Armor Chest",	#doublejump, ventus
    "Castle - Raval Ore x500 Chest",
    "Castle - Pot Room Top of West Tower",
    "Castle - Defeat Faleon",	    #doublejump, ventus, dash
    "Castle - Topaz Chest",	            #doublejump
    "Castle - Pot Top Of East Tower",   #doublejump, ventus
    "Castle - Raval Ore x250 Chest",    #dash_double + ventus
    "Castle - Raval Ore x320 Chest",    #terra + doublejump
    "Castle - Place Organ Pipe",        #Need Organ Pipe
    "Castle - Place Holy Cross",        #Need Holy Cross
    "Castle - Place Ivory Key",         #Need Ivory Key
    "Castle - Pot Boulder Room 1",		#stoneshoes
    "Castle - Pot Boulder Room 2",		#stoneshoes
    "Castle - Pot Lava Room",			#doublejump, ventus
    "Castle - Battle Shield Chest",		#doublejump + terra, ventus + terra
    "Castle - Raval Ore x380 Chest",	#Nightgem
    "Castle - Defeat Zellfel",			#Nightgem

    ### Castle Dungeon ###
    "Dungeon - Pot First Room Left",        #doublejump, ventus,
    "Dungeon - Pot Jump Area",              #doublejump, ventus,
    "Dungeon - Battle Saber Chest",         #ventus, #doublejump + terra_jump1
    "Dungeon - Pot First Room Stairs",      #ventus, #doublejump + terra_jump1
    "Dungeon - Defeat Zirduros",
    #"Clock - Open Clock Tower Door",       #clock_key
    "Clock - Ruby Chest",                   #doublejump + clock_key + ventus, clock_key + doublejump + ignis

    ### Clock Tower ###
    "Clock - Raval Ore x350 Chest",
    "Clock - Pot Sunset Room",
    "Clock - Pot Darkness Room",
    "Clock - Pot Light Room",
    "Clock - Pot Room After Climb",
    "Castle - Defeat Chester",

    ### Genos Island ###
    "Genos - Defeat Dularn",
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



    ### ROOM SANITY ###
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

    "(ROOM) Quarry - Storehouse Dularn room #69",
    "(ROOM) Quarry - Storehouse Chest room #56",

    "(ROOM) Illburn - Entrance #84",
    "(ROOM) Illburn - Standalone house #85",
    "(ROOM) Illburn - Road to ruins #97",
    "(ROOM) Illburn - Corridor with upper room #86",
    "(ROOM) Illburn - Upper room #87",
    "(ROOM) Illburn - Road to inner ruins #98", #Same rules as upper rules pot
    "(ROOM) Illburn - Corridor in inner ruins #88",
    "(ROOM) Illburn - First Trap room #89",
    "(ROOM) Illburn - Room with Red Chest #90",
    "(ROOM) Illburn - Room with 3 torches #91",
    "(ROOM) Illburn - Corridor in inner ruins #92", #Start of illburn_right
    "(ROOM) Illburn - Second Trap room #94",
    "(ROOM) Illburn - Torch wall room #93",
    "(ROOM) Illburn - Snakey Corridor #95",
    "(ROOM) Illburn - Outside with breakable wall #99",
    "(ROOM) Illburn - Behind Breakable wall #100", #Same rules as Spirit Necklace Chest
    "(ROOM) Illburn - Corridor start of end #96",
    "(ROOM) Illburn - End with pot #101",
    "(ROOM) Illburn - Crossroads room end #102",
    "(ROOM) Illburn - End top room #103",
    "(ROOM) Illburn - End bottom room #104",
    "(ROOM) Illburn - Chester Boss room #108",
    "(ROOM) Illburn - Being Sparta kicked #105",

    "(ROOM) Lava - Falling to Lava Zone #126",
    "(ROOM) Lava - Drop-Off save room #109",
    "(ROOM) Lava - First room #110",
    "(ROOM) Lava - Left above Firewyrm #111",
    "(ROOM) Lava - First lavafloor #112", 
    "(ROOM) Lava - Lava road to chest #113", #Firewyrm
    "(ROOM) Lava - Descent lava area #114",
    "(ROOM) Lava - Saveroom lava area #115",
    "(ROOM) Lava - Guilen Boss room #128",
    #"(ROOM) Lava - Ventus Bracelet room #116",
    "(ROOM) Lava - Firewyrm pit #117",
    "(ROOM) Lava - Mozgouz room #118",
    "(ROOM) Lava - Room south #119",
    "(ROOM) Lava - Room with Breakable wall #122",
    "(ROOM) Lava - Behind Breakable wall #125", #terra
    "(ROOM) Lava - Right side area 1 #120",
    "(ROOM) Lava - Room atop ledge #121", #Doubelejump
    "(ROOM) Lava - Save room with Brocia Serum #123",
    "(ROOM) Lava - Gyalva Boss room #130",
    "(ROOM) Lava - Room back to ruins #124",
    "(ROOM) Lava - Room in ruins with gap #106",

    "(ROOM) Mine - First room #70",
    "(ROOM) Mine - Second room #71",
    "(ROOM) Mine - First Mine Shaft #72",
    "(ROOM) Mine - Story monument room #73",
    "(ROOM) Mine - Right of First Mine Shaft #74",

    "(ROOM) Mine - Room left of First Mine Shaft #75",
    "(ROOM) Mine - Room with pond #76",
    "(ROOM) Mine - Room with long gap to chest #77",
    "(ROOM) Mine - Room under long gap #78",
    "(ROOM) Mine - Second Mine Shaft #79",
    "(ROOM) Mine - Cliff parkour #80",
    "(ROOM) Mine - Istersiva Save room #81",
    "(ROOM) Mine - Istersiva Boss room #83",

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

    "(ROOM) Mountain - Path after Boss #137",
    "(ROOM) Mountain - Outside Cabin #138",
    "(ROOM) Mountain - Berhardt's Cabin #33",
    "(ROOM) Mountain - Path after Cabin #139",
    "(ROOM) Mountain - Outside Icebound Cave #140",

    "(ROOM) Cave - Entrance #147",
    "(ROOM) Cave - Large gap room #148",
    "(ROOM) Cave - Ice room under gap #149",
    "(ROOM) Cave - Road back to Large gap room #150",

    "(ROOM) Cave - Ice Parkour #151",
    "(ROOM) Cave - Ice room under Parkour #152",
    "(ROOM) Cave - Stone Shoes Chest #153",
    "(ROOM) Cave - Cave after Parkour #154",
    "(ROOM) Cave - Large room #155",
    "(ROOM) Cave - Vertical cave room #156",
    "(ROOM) Cave - Gildias Save room #157",
    "(ROOM) Cave - Gildias Boss room #159",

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

    "(ROOM) Dungeon - Entrance #190",
    "(ROOM) Dungeon - Bigger room #191",
    "(ROOM) Dungeon - parkour room #192",
    "(ROOM) Dungeon - Zirduros Save room #193",
    "(ROOM) Dungeon - Zirduros Boss room #196",
    "(ROOM) Dungeon - Prisoner room #194",
    "(ROOM) Dungeon - Outside Clock Tower #197",

    "(ROOM) Clock - Moonstar Statue room #198",
    "(ROOM) Clock - Sunset Statue room #199",
    "(ROOM) Clock - Darkness Statue room #201",
    "(ROOM) Clock - Light Statue room #202",
    "(ROOM) Clock - Top of Clock Tower #203",
    "(ROOM) Clock - Chester2 Boss Save room #204",
    "(ROOM) Clock - Chester2 Boss room #206",
    "(ROOM) Clock - Top of Castle #208",

    "(ROOM) Genos - On the Boat #211",
    "(ROOM) Genos - Dularn2 Save room #209",
    "(ROOM) Genos - Dularn2 Boss room #213",
    "(ROOM) Genos - Huge multiscreen room #214",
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

   


]

location_name_to_id = {name: BASE_ID + i for i, name in enumerate(location_names)}
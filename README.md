# Ys: The Oath in Felghana - Archipelago

Archipelago randomizer world for *Ys: The Oath in Felghana*.

I've found the world to be very stable, without any crashes or softlocks.
The problems that it do have is a bit wonky Store locations, and some of the logic chains in Valestein Castle.

## AI USAGE ##
This randomizer does use vibe coding, by using the free version of Grok, and free version of Gemini.\
The Client GUI and Game Notification Overlay is vibecoded and added without too much editing.\
The Archipelago library interaction started as vibecoding, without much understanding.\
Some memory functions started by consulting Ai (e.g give_item), but has evolved to not needing Ai with gaining more understanding of Python.\
Ai has been used to teach me about Python, pymem, Cheat Engine.

All the memory addresses, flags and other useful data have been manually found in Cheat Engine, no Ai has been used for that.\
Nothing has been used to access, modify, debug or decompile the original game, only manual searching and experimentation using Cheat Engine.\
All of the logic has been made and created manually, with no Ai help.

I have learnt a lot about Python, pymem, Cheat Engine and more, so hopefully my next apworld, and new releases of this apworld, will use way less Ai.\
I also contemplated to not even post this apworld, since it was made possible by Ai, but I wanted to share it anyways, especially since I have gotten to enjoy many other peoples apworlds.

My goal is to remove and reduce the amount of Ai in every new release of this world.

## Locations (151) ##
1. Shop Items
2. All Chests
3. All Pots
4. Giving Berm Leaves to Hugo, giving Bob's Pendant
5. Defeating the Bosses

Note: I have added all the chests and pots manually, and I kept finding new ones. Feel free to tell me if you found something I've missed.

Nothing should be missable and nothing should become softlocked.\
Logic is fully working, but the Castle do need some more work.\
Some Logic may not be the most beginner friendly.\
Any item given by other NPCs or that is found in the Overworld except Bob's Pendant (i.e Ventus Bracelet, Brocia Serum) are not a location, but those items are randomized into the pool.\
Bob's Pendant is currently locked to its Vanilla location, but the reward for giving it is not.
   
## Items ##
1. Swords, Shields and Armor are all Progressive, that auto-equip the best one when obtaining it. (5 of each, total 15, with an option to add aditional to the pool)
2. Bracelets and gemstones are all randomized individually, but can be set to Progressive as an option.
3. All accessories, with an option that auto-equips them when needed.
4. All the items + an ap-only "Magic Wallet" item.
5. XP and Raval Ore in various amounts. (boring filler)
6. Traps.\
"Armless Trap": You can't attack, doublejump or use any magic for a short while.\
"Slippery Trap": The game get Ice-physics for a short while.\
(Feel free to give more ideas for fun traps).

Note: Katol Elixirs, Illusion Mirror and Amulet are currently infinite uses.\
Extra: You start with the "Wing Talisman" item, so you can't get stuck in e.g the "Lava Zone" if you get there early.\
Extra: You also start with the "Map of Felghana" item, because some important early flags are checking if you have it.


## Special Options ##
1. Keyring option: Can add an item that gives all the 3 keys ("Storehouse Key", "Ruins Key", "Clock Tower Key")
2. Choose how many of the 4 statues are needed to access Valestein Castle.
3. Choose how many of the 12 bosses are needed to access Genos Island.
4. Option to auto-equip accessories depending on the room you are in.
5. Brocia Serum rework, can be used to set your level or just give flat-xp.
6. Can split Double Jump into area specific versions.
7. Remove Traps from the Item Pool and/or change % of filler to Traps.

## GOAL ##
The Goal is sent when defeating Galbalan on Genos Island.

## Requirements ##
- Archipelago 0.6.7+
- Ys: The Oath in Felghana (Steam), [Default Public Version Mar 11, 2020] #Not tested on anything else
- Start it using the DirectX9 version (Just start the game normally, do not choose DirectX8)
- Only tested on Windows 11

## Installation ##
1. Download the latest 'Ys_Felghana.apworld' from the Releases page.
2. Place it in your 'custom_worlds' folder.
3. Download the yaml and edit it as you like, then place it in the 'Players' folder (or generate yaml templates and create you own).

## Client ##
When the apworld is in the custom_worlds folder, The "Ys Felghana Client" will appear in the Archipelago Launcher.

-- How to Use --
1. Launch the Game on steam.
2. Start a New Game, or load a previous save (it does not skip the opening cutscene, but you can prepare a save that already start after it).
3. Start the 'Ys Felghana Client' in the Archipelago Launcher, input the server:port, slot_name and password (if any).
4. The Client should say: "=== Successfully connected to Archipelago! ===".

-- Overlay --\
The client does give an overlay to the game window, that will show you when you recieve items or send locations.
The client does not change any assets in the game, so opening the Ignis Bracelet Chest will still play the vanilla animation (which will be wrong from what is actually sent).

Note: Starting other old saves WILL send out any locations that save has gotten, so don't do that unless you want to mess up the world for everyone, it might also remove items from that save, so do not save over any saves you don't want to mess up

## Quirks and logic specific to this randomizer ##
- Many cutscenes are skipped or removed, there is no escort quest, Dogi does not throw you the Terra Bracelet and you can just walk over the gap.\
  The most noticeable cutscene that remain is the first time you fight Chester and he throws you down to the Lava Zone.
- When in Redmont some of your Equipment might/will disappear, this is because of the way the flags in the store works. Just exit the town and they will all come back, this approach does however sadly prevent you from upgrading some equipment.
- Abandonded Mine will only be accessible when you have the "Nightfire Gem" item.
- Due to the way you get XP as items and the possibility of the Brocia Serum giving XP and levels, there should not be any real grinding in this apworld.
- However, being granted access to hard areas (Elderm Mountain, Valestein Castle) as early sphere's might have you needing to just run and avoid as much as you can.

## Known Issues ##
- The Stone Shoes might not work correctly when auto equipped upon entering a room, if the first surface you touch in that room is ice.
- Don't mind the dead guards outside Redmont, just reset the room (go inside the Town, or away from the Town), they will disappear either way.
- The room where the Ventus Bracelet is in Vanilla: Don't go in there, you might be "softlocked" from the lava chase, just use the Wing Talisman if this happens (The Ventus location is not a location in this AP).
- The Boss "Guilen" (boss by the Vanilla Ventus Bracelet) will spawn if you walk to the start of the corridor towards Vanilla Ventus Bracelet (You must have obtained the Ventus Bracelet).
- The Armless Trap also make it so you keep healing to full health.

## Credits
- Created by polkagrisar

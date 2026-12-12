"""
File Name: main.py
Author: Michael Ferguson
Version: 12-12-2026
Section: F26
Description: Main interactive house that combines everyone's work.
"""

#Imports everything from the other files
from michaels_rooms import entryway, living_room, hallway
from kaspers_rooms import master_bedroom, kids_bedroom, attic
from collins_rooms import kitchen, bathroom, basement
from inventory import handle_inventory_command, show_inventory
from save_load_feature import handle_save_load_command, load_progress

#Fixes the different names of the two bedrooms
def normalize_room_name(room_name):
    cleaned = room_name.strip().lower()
    aliases = {
        "kids' bedroom": "kids bedroom",
        "bedroom": "master bedroom",
    }
    return aliases.get(cleaned, cleaned)

#Works on syncing the inventories
def sync_inventories(player_inventory, house_state):
    for item in player_inventory:
        if item not in house_state["inventory"]:
            house_state["inventory"].append(item)
    for item in house_state["inventory"]:
        if item not in player_inventory:
            player_inventory.append(item)

#Runs the actual game loop
def main():
    #Some items that the player can have
    room_items = {
        "entryway": ["spare house key", "umbrella"],
        "living room": ["tv remote"],
        "hallway": ["flashlight", "spare batteries"],
        "kitchen": [],
        "bathroom": [],
        "basement": [],
        "master bedroom": [],
        "kids bedroom": [],
        "attic": [],
    }

    #Loads saved progress or starts a new file
    current_room, inventory, room_states = load_progress()
    current_room = normalize_room_name(current_room)

    #Dictionary that's required
    house_state = {
        "power_on": room_states.get("power_on", False),
        "oven_on": room_states.get("oven_on", False),
        "inventory": list(inventory),
    }

    #Room names in the house
    room_handlers = {
        "entryway": lambda cmd: entryway(cmd),
        "living room": lambda cmd: living_room(cmd),
        "hallway": lambda cmd: hallway(cmd),
        "master bedroom": lambda cmd: master_bedroom(cmd),
        "kids bedroom": lambda cmd: kids_bedroom(cmd),
        "attic": lambda cmd: attic(cmd),
        "kitchen": lambda cmd: kitchen(house_state, cmd),
        "bathroom": lambda cmd: bathroom(house_state, cmd),
        "basement": lambda cmd: basement(house_state, cmd),
    }
    #Starting menu
    print("\nWelcome to the Interactive House!")
    print("Commands: room exits/interactables, 'inventory', 'take <item>', 'drop <item>', 'save', 'load', or 'quit'.")

    #Shows room overview
    if current_room in room_handlers:
        room_handlers[current_room]("")
    #Goes to entryway if room is unrecognizable
    else:
        current_room = "entryway"
        room_handlers[current_room]("")
    #Loop that runs until the user exits the house or quits
    while True:
        #Syncs states
        sync_inventories(inventory, house_state)
        room_states["power_on"] = house_state["power_on"]
        room_states["oven_on"] = house_state["oven_on"]

        #Prompts the user for an action
        user_input = input("\n> ").strip()
        cleaned = user_input.lower()

        #Ignores blank inputs
        if cleaned == "":
            continue

        #Quit command
        if cleaned in ["quit", "exit"]:
            print("Thanks for playing Interactive House!")
            break

        #Save/Load commans
        elif cleaned in ["save", "load"]:
            current_room, inventory, room_states = handle_save_load_command(
                cleaned, current_room, inventory, room_states
            )
            current_room = normalize_room_name(current_room)
            #Restores the values after loading
            house_state["power_on"] = room_states.get("power_on", False)
            house_state["oven_on"] = room_states.get("oven_on", False)
            house_state["inventory"] = list(inventory)
            #Shows the loaded room's overview
            if current_room in room_handlers:
                room_handlers[current_room]("")
            continue

        #Handles inventory actions
        elif (
            cleaned in ["inventory", "inv", "items"]
            or cleaned == "take"
            or cleaned.startswith("take ")
            or cleaned == "drop"
            or cleaned.startswith("drop ")
        ):
            handle_inventory_command(user_input, current_room, room_items, inventory)
            house_state["inventory"] = list(inventory)
            continue

        #Fixes the exit and leave commands that differ
        room_command = user_input
        if current_room in ["master bedroom", "kids bedroom", "attic", "bathroom"] and cleaned == "hallway":
            room_command = "leave"
        elif current_room in ["kitchen", "basement"] and cleaned == "living room":
            room_command = "leave"

        #Passes the command's function
        previous_room = current_room
        next_room = room_handlers[current_room](room_command)
        next_room = normalize_room_name(next_room)

        # Grants key/flashlight rewards for Kasper's rooms
        if current_room == "master bedroom" and cleaned == "nightstand":
            if "toy chest key" not in inventory:
                inventory.append("toy chest key")
                print("You put the toy chest key into your inventory.")
        elif current_room == "kids bedroom" and cleaned == "toy chest":
            if "toy chest key" in inventory and "flashlight" not in inventory:
                inventory.append("flashlight")
                print("You use the toy chest key to unlock the chest and find a flashlight.")

        #Ends the game when the user is outside
        if next_room == "outside":
            print("You stepped outside and finished your visit.")
            break

        #Updates the current room and shows its overview
        if next_room != previous_room and next_room in room_handlers:
            current_room = next_room
            room_handlers[current_room]("")

#Starts the game if main.py is ran directly
if __name__ == "__main__":
    main()

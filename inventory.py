"""
File Name: inventory.py
Author: Michael Ferguson
Version: 12-11-2026
Section: F26
Description: Player inventory system for the house.
"""

#Cleans the user's input
def clean_input(text):
    return text.strip().lower()

#Shows the player's current inventory
def show_inventory(inventory):
    if len(inventory) == 0:
        print("Your inventory is currently empty.")
    else:
        print("Inventory:", ", ".join(inventory)) #Joins items with commas

#Has the player pick up items and puts them into their inventory
def pick_up_item(room_name, item_name, room_items, inventory):
    #Makes rooms and items have a 'clean' format
    room = clean_input(room_name) 
    item = clean_input(item_name)

    #Checks if the room has any listed items
    if room not in room_items or len(room_items[room]) == 0:
        print("There are no items to pick up in this room.")
        return False

    #Checks if that item is actually in the room
    if item not in room_items[room]:
        print(f"There is no '{item}' here to pick up.")
        print("Items available here:", ", ".join(room_items[room]))
        return False

    #Moves the item to the player's inventory
    room_items[room].remove(item)
    inventory.append(item)
    print(f"You picked up the {item} and added it to your inventory!")
    return True

#Drops an item from the inventory into the current area
def drop_item(room_name, item_name, room_items, inventory):
    #Makes rooms and items have a 'clean' format
    room = clean_input(room_name) 
    item = clean_input(item_name)

    #Ensures that the player is holding it before dropping the item
    if item not in inventory:
        print(f"You don't have '{item}' in your inventory.")
        return False

    inventory.remove(item)
    room_items.setdefault(room, []).append(item)
    print(f"You dropped the {item} in the {room}.")
    return True

#Command that handles inventory, takes an item, or drops an item using if/elif/else statements
def handle_inventory_command(command, current_room, room_items, inventory):
    cleaned = clean_input(command)
    #Views current items in the inventory
    if cleaned in ["inventory", "inv", "items"]:
        show_inventory(inventory)
        return True
    #Handles 'take' alone and "take 'item'" edge cases
    elif cleaned == "take" or cleaned.startswith("take "):
        item_to_take = cleaned[4:].strip()
        if item_to_take == "":
            print("Specify what you want to take (for example: 'take spare house key').")
        else:
            pick_up_item(current_room, item_to_take, room_items, inventory)
        return True
    #Handles 'drop' alone and "drop 'item'" edge cases 
    elif cleaned == "drop" or cleaned.startswith("drop "):
        item_to_drop = cleaned[4:].strip()
        if item_to_drop == "":
            print("Specify what you want to drop (for example: 'drop flashlight').")
        else:
            drop_item(current_room, item_to_drop, room_items, inventory)
        return True
    #Counters unrecognized commands
    else:
        print(f"Invalid inventory command '{command}'. Try 'inventory', 'take <item>', or 'drop <item>'.")
        return False

#Test for inventory actions
if __name__ == "__main__":
    #Items in the rooms that the player can pick up
    house_items = {
        "entryway": ["spare house key"],
        "living room": ["tv remote"],
        "hallway": ["flashlight"],
    }

    player_bag = []
    handle_inventory_command("inventory", "entryway", house_items, player_bag)
    handle_inventory_command("take spare house key", "entryway", house_items, player_bag)
    handle_inventory_command("inventory", "entryway", house_items, player_bag)
    handle_inventory_command("drop spare house key", "living room", house_items, player_bag)

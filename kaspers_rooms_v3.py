"""
File Name: kaspers_rooms.py
Author: Kasper Hunt
Version: 12-12-2026 (3rd version)
Section: C
Description: This is part of our interactive house, and I am doing 3 rooms (Master Bedroom, Kids Bedroom, and Attic).
"""

#Ignore lines 11-37 when synthesizing program as it is on Michael's

#Formats the input text so it's not case sensitive
def clean_input(text):
    return text.strip().lower()

#Makes sure the item and action can be done before making the result
def handle_interactable(room_name, item, action, valid_actions, interactables):
    #Checks if the item is in the room
    if item not in interactables:
        print(f"There is no {item} to interact with in the {room_name}.")
        print("Available interactables:", ", ".join(interactables.keys()))
        return False

    #Checks if the input is blank
    if action == "":
        print(f"What do you want to do with the {item}?")
        print("Try actions like:", ", ".join(valid_actions))
        return False

    #Checks if the input is allowed in the room
    if action not in valid_actions:
        print(f"You can't {action} the {item} in the {room_name}.")
        print("Valid actions here:", ", ".join(valid_actions))
        return False

    #Prints the result for the interactable
    print(interactables[item])
    return True
#End of ignore


#Code to include below

#Contains all the information for the master bedroom
def master_bedroom(command="", inventory=None):
    #Adds an inventory if one doesn't already exist
    if inventory is None:
        inventory = []
    #Where the user can go from the master bedroom
    exits = ["hallway"]
    #Valid actions
    valid_actions = ["inspect", "use", "check", "open"]
    #Valid interactables
    interactables = {
        "bed": "You lay upon the bed. It's so comfortable you feel as if you could spend the the rest of your life doing nothing but laying in it.",
        "closet": "You open the comically large closet to find rows of clothes. What else would be in there?",
        "nightstand": "You peer over at the nightstand.",
    }
    

    #Makes the input "clean"
    cleaned = clean_input(command)
    
    #Room overview
    if cleaned == "":
        print("\n----Master Bedroom----")
        print("You are in the Master Bedroom, connecting to the hallway.")
        print("Interactables:", ", ".join(interactables.keys()))
        print("Exits:", ", ".join(exits))
        return "master bedroom"
    #Handles exits
    elif cleaned == "leave":
        print(f"You quietly exit the Master Bedroom and enter the Hallway.")
        return "hallway"
        
    #Handles valid interactions
    elif cleaned in interactables:
        handle_interactable("master bedroom", cleaned, "inspect", valid_actions, interactables)
        if cleaned == "nightstand":
            if "toy chest key" not in inventory:
                inventory.append("toy chest key")
                print("You see a glass of water and something shiny next to it. Grabbing it you find it to be a key with a label on it that says 'toy chest.'")
                print("You put the 'toy chest key' into your inventory.")
            else:
                print("Well the water did look refreshing last time so you take a drink from it. It is important to stay hydrated.")
        return "master bedroom"
    #"toy chest key" is used in the kids room
    #Counters invalid inputs
    else:
        print(f"Invalid input '{command}' in the Master Bedroom.")
        print("Enter an interactable (", ", ".join(interactables.keys()), ") or an exit (", ", ".join(exits), ").")
        return "master bedroom"

#Contains all the information for the kids bedroom
def kids_bedroom(command="", inventory=None):
    #Adds an inventory if one doesn't already exist
    if inventory is None:
        inventory = []
    #Where the user can go from the kids bedroom
    exits = ["hallway"]
    #Valid actions
    valid_actions = ["inspect", "use", "check", "open"]
    #Valid interactables
    interactables = {
        "cradle": "Looking into the cradle, you find a stuffed bear. As soft as it is, you decide not to take it as the child would be sad.",
        "toys": "You see toys all across the floor, most from a popular sci-fi franchise. Looks like the kid playing prior was reenacting a fight at a frigid location.",
        "toy chest": "You attempt to open the chest but find it to be locked. You must find the key as who knows what could be in there.",
    }
    

    #Makes the input "clean"
    cleaned = clean_input(command)
    
    #Room overview
    if cleaned == "":
        print("\n----Kids Bedroom----")
        print("You are in the Kids Bedroom, connecting to the hallway.")
        print("Interactables:", ", ".join(interactables.keys()))
        print("Exits:", ", ".join(exits))
        return "kids bedroom"
    #Handles exits
    elif cleaned == "leave":
        print(f"You gently exit the Kids Bedroom and return to the Hallway.")
        return "hallway"
    #Opens toy chest with toy chest key
    elif cleaned == "toy chest":
        if "toy chest key" in inventory:
            if "book" not in inventory:
                inventory.append("book")
                print("You use the toy chest key to unlock the chest. After a jingle plays you open it to discover a book. Knowledge is power after all.")
            else:
                print("You've already grabbed everything useful in here.")
        else:
            print(interactables["toy chest"])
        return "kids bedroom"
    #Handles valid interactions
    elif cleaned in interactables:
        handle_interactable("kids bedroom", cleaned, "inspect", valid_actions, interactables)
        return "kids bedroom"
    #Counters invalid inputs
    else:
        print(f"Invalid input '{command}' in the Kids Bedroom.")
        print("Enter an interactable (", ", ".join(interactables.keys()), ") or an exit (", ", ".join(exits), ").")
        return "kids bedroom"

#Contains all the information for the attic
def attic(command="", inventory=None):
    #Adds an inventory if one doesn't already exist
    if inventory is None:
        inventory = []
    #Where the user can go from the attic
    exits = ["hallway"]
    #Valid actions
    valid_actions = ["inspect", "use", "check", "open"]
    #Valid interactables
    interactables = {
        "doll": "You approach the eerie doll, but just as your about to grab it, you hear a creak behind you. Quickly looking over your shoulder you spot nothing, but when you turn back around the doll is gone.",
        "window": "Looking out the window, you can see a bright and sunny day outside and a couple walking their dog past the house.",
        "painting": "You take a look at the painting leaning against the wall. It's a bunch of dogs playing poker. Feels like something gotten from inheritance that wasn't really wanted but couldn't seem to part with.",
    }

    #Makes the input "clean"
    cleaned = clean_input(command)
    
    #Room overview
    if cleaned == "":
        print("\n----Attic----")
        print("You are in the Attic, right above the hallway.")
        print("Interactables:", ", ".join(interactables.keys()))
        print("Exits:", ", ".join(exits))
        return "attic"
    #Handles exits
    elif cleaned == "leave":
        print(f"You carefully leave the Attic and enter the Hallway.")
        return "hallway"
        
    #Handles valid interactions
    elif cleaned in interactables:
        handle_interactable("attic", cleaned, "inspect", valid_actions, interactables)
        return "attic"
    #Counters invalid inputs
    else:
        print(f"Invalid input '{command}' in the Attic.")
        print("Enter an interactable (", ", ".join(interactables.keys()), ") or an exit (", ", ".join(exits), ").")
        return "attic"

#Runs quick tests when the file is ran
if __name__ == "__main__":
    current = master_bedroom()
    current = master_bedroom("leave")
    current = kids_bedroom()
    current = kids_bedroom("leave") #Should reject 'leave' in the Living Room
    current = attic()
    current = attic("leave") #Should 'leave' through the Entryway front door


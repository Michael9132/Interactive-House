"""
File Name: michaels_rooms.py
Author: Michael Ferguson
Version: 12-11-2026
Section: F26
Description: This is part of our interactive house, and I am doing 3 rooms (Entryway, Living Room, and Hallway).
"""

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

#Contains everything about the entryway room
def entryway(command=""):
    #Shows where the user can go from the entryway
    exits = ["living room", "leave"]
    #Shows valid actions
    valid_actions = ["inspect", "use", "check", "open"]
    #Shows valid interactables
    interactables = {
        "welcome mat": "You lift the welcome mat and find a spare house key underneath it.",
        "coat rack": "You hang your coat on the rack and notice an umbrella next to it.",
        "front door": "This is the front door. Type 'leave' to exit the house.",
    }

    #Makes the input "clean"
    cleaned = clean_input(command)

    #Shows room overview
    if cleaned == "":
        print("\n----Entryway----")
        print("You are at the front door in the entryway.")
        print("Interactables:", ", ".join(interactables.keys()))
        print("Exits:", ", ".join(exits))
        return "entryway"
    #Handles exits
    elif cleaned in exits:
        if cleaned == "leave":
            print("You leave through the front door. Goodbye!")
            return "outside"
        else:
            print("You walk from the Entryway into the Living Room.")
            return "living room"
    #Handles valid interactions
    elif cleaned in interactables:
        handle_interactable("Entryway", cleaned, "inspect", valid_actions, interactables)
        return "entryway"
    #Counters invalid inputs
    else:
        print(f"Invalid input '{command}' in the Entryway.")
        print("Enter an interactable (", ", ".join(interactables.keys()), ") or an exit (", ", ".join(exits), ").")
        return "entryway"

#Contains everything about the living room
def living_room(command=""):
    #Shows where the user can go from the living room
    exits = ["entryway", "kitchen", "basement", "hallway"]
    #Shows valid actions
    valid_actions = ["inspect", "use", "sit", "nap", "toggle"]
    #Shows valid interactables
    interactables = {
        "sofa": "You sit down on the soft sofa and take a quick rest.",
        "lamp": "You toggle the floor lamp to brighten the living room.",
        "coffee table": "You check the coffee table and see a TV remote and coaster.",
    }

    #Makes the input "clean"
    cleaned = clean_input(command)

    #Shows room overview
    if cleaned == "":
        print("\n----Living Room----")
        print("You are in the living room connecting to the entryway, kitchen, basement, and hallway.")
        print("Interactables:", ", ".join(interactables.keys()))
        print("Exits:", ", ".join(exits))
        return "living room"
    #Handles exits
    elif cleaned in exits:
        print(f"You head from the Living Room to the {cleaned.title()}.")
        return cleaned
    #Handles valid interactions
    elif cleaned in interactables:
        handle_interactable("Living Room", cleaned, "inspect", valid_actions, interactables)
        return "living room"
    #Counters invalid inputs
    else:
        print(f"Invalid input '{command}' in the Living Room.")
        print("Enter an interactable (", ", ".join(interactables.keys()), ") or an exit (", ", ".join(exits), ").")
        return "living room"

#Contains everything about the hallway
def hallway(command=""):
    #Shows where the user can go from the hallway
    exits = ["living room", "bathroom", "kids' bedroom", "bedroom", "attic"]
    #Shows valid actions
    valid_actions = ["inspect", "use", "open", "look"]
    #Shows valid interactables
    interactables = {
        "wall mirror": "You look at the tall wall mirror in the hallway.",
        "hall cabinet": "You open the hall cabinet and see spare bulbs and batteries.",
        "family photos": "You look at the framed photos hanging in the hallway.",
    }

    #Makes the input "clean"
    cleaned = clean_input(command)

    #Shows room overview
    if cleaned == "":
        print("\n----Hallway----")
        print("You are in the hallway connecting to the living room, bathroom, kids' bedroom, bedroom, and attic.")
        print("Interactables:", ", ".join(interactables.keys()))
        print("Exits:", ", ".join(exits))
        return "hallway"
    #Handles exits
    elif cleaned in exits:
        print(f"You walk from the Hallway to the {cleaned.title()}.")
        return cleaned
    #Handles valid interactions
    elif cleaned in interactables:
        handle_interactable("Hallway", cleaned, "inspect", valid_actions, interactables)
        return "hallway"
    #Counters invalid inputs
    else:
        print(f"Invalid input '{command}' in the Hallway.")
        print("Enter an interactable (", ", ".join(interactables.keys()), ") or an exit (", ", ".join(exits), ").")
        return "hallway"


#Runs quick tests when the file is ran
if __name__ == "__main__":
    current = entryway()
    current = entryway("living room")
    current = living_room()
    current = living_room("leave") #Should reject 'leave' in the Living Room
    current = living_room("entryway")
    current = entryway("leave") #Should 'leave' through the Entryway front door

"""
File Name: Collins_Rooms.py
Author: Collin Weide
Version: 12-11-2026
Section: C
Description: Three rooms all made with different interactable items and objects. The rooms are the kitchen, the bathroom, and the basement. 
"""
#Might need to redo a few things if compatility requires it. 
#Most functions in blocks like valid_actions and such are heavily made using Kaspers code as a blueprint to keep it as compatible as possible

#Used later on by interactable objects
house_state = {
    "power_on": False,
    "oven_on": False,
    "inventory": []
}

#Both function blocks below use code from Kasper. Ignore lines when used in tandem with Michael's code. 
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

#Contains all the information for the kitchen
def kitchen(house_state, command=""):

    #Where the user can go from the kitchen
    exits = ["living room"]

    #Valid actions
    valid_actions = ["inspect", "use", "check", "open"]

    #Valid interactables
    interactables = {
        "fridge": "You open the fridge to find some questionable leftovers.",
        "oven": "A fairly ordinary electric oven.",
        "cabinet": "A wooden cabinet containing various kitchen supplies.",
    }

    #Makes the input clean
    cleaned = clean_input(command)

    #Room overview
    if cleaned == "":
        print("\n----Kitchen----")
        print("You are in the Kitchen, connecting to the Living Room.")
        print("Interactables:", ", ".join(interactables.keys()))
        print("Exits:", ", ".join(exits))
        return "kitchen"

    #Handles exits
    elif cleaned == "leave":
        print("You leave the Kitchen and enter the Living Room.")
        return "living room"

    #Handles the oven
    elif cleaned == "oven":
        if not house_state["power_on"]:
            print("The oven has no power.")
            print("Perhaps you should check the fuse box.")

        elif house_state["oven_on"]:
            house_state["oven_on"] = False
            print("You turn off the oven.")

        else:
            house_state["oven_on"] = True
            print("You turn on the oven.")

        return "kitchen"

    #Handles the cabinet
    elif cleaned == "cabinet":
        if "toolbox key" not in house_state["inventory"]:
            print("You search through the cabinet and find a small key.")
            print("Toolbox key added to inventory.")
            house_state["inventory"].append("toolbox key")

        else:
            print("You find nothing else of interest in the cabinet.")
        return "kitchen"

    #Handles normal interactions
    elif cleaned in interactables:
        handle_interactable("kitchen", cleaned, "inspect", valid_actions, interactables)
        return "kitchen"

    #Counters invalid inputs
    else:
        print(f"Invalid input '{command}' in the Kitchen.")
        print("Enter an interactable (", ", ".join(interactables.keys()), ") or type 'leave' to exit.")
        return "kitchen"
    
    #Contains all the information for the bathroom
def bathroom(house_state, command=""):
    #Where the user can go from the bathroom
    exits = ["hallway"]

    #Valid actions
    valid_actions = ["inspect", "use", "check", "open"]

    #Valid interactables
    interactables = {
        "mirror": "You inspect the mirror.",
        "sink": "You inspect the sink.",
        "medicine cabinet": "You inspect the medicine cabinet.",
    }

#Makes the input clean
    cleaned = clean_input(command)

    #Room overview
    if cleaned == "":
        print("\n----Bathroom----")
        print("You are in the Bathroom, connecting to the Hallway.")
        print("Interactables:", ", ".join(interactables.keys()))
        print("Exits:", ", ".join(exits))
        return "bathroom"

#Handles exits
    elif cleaned == "leave":
        print("You leave the Bathroom and enter the Hallway.")
        return "hallway"

    #Handles valid interactions
    elif cleaned in interactables:
        handle_interactable("bathroom", cleaned, "inspect", valid_actions, interactables)
        return "bathroom"

#Counters invalid inputs
    else:
        print(f"Invalid input '{command}' in the Bathroom.")
        print("Enter an interactable (", ", ".join(interactables.keys()), ") or type 'leave' to exit.")
        return "bathroom"

#Contains all the information for the basement
def basement(house_state, command=""):

    #Where the user can go from the basement
    exits = ["living room"]

    #Valid actions
    valid_actions = ["inspect", "use", "check", "open"]

    #Valid interactables
    interactables = {
        "fuse box": "An old electrical fuse box.",
        "toolbox": "A large metal toolbox secured with a lock.",
        "cardboard box": "A dusty cardboard box full of old belongings.",
    }

    #Makes the input clean
    cleaned = clean_input(command)

    #Room overview
    if cleaned == "":
        print("\n----Basement----")
        print("You are in the Basement, below the Living Room.")
        print("Interactables:", ", ".join(interactables.keys()))
        print("Exits:", ", ".join(exits))
        return "basement"

    #Handles exits
    elif cleaned == "leave":
        print("You walk upstairs and enter the Living Room.")
        return "living room"

    #Handles the fuse box
    elif cleaned == "fuse box":
        if house_state["power_on"]:
            house_state["power_on"] = False
            house_state["oven_on"] = False
            print("You disconnect the power.")

        else:
            house_state["power_on"] = True
            print("You restore the power.")

        return "basement"

    #Handles the toolbox
    elif cleaned == "toolbox":
        if "toolbox key" in house_state["inventory"]:
            print("You unlock the toolbox using the key.")
            print("Inside you find an assortment of old tools.")

        else:
            print("You attempt to open the toolbox, but it is locked.")
            print("You need to find a key.")

        return "basement"

    #Handles normal interactions
    elif cleaned in interactables:
        handle_interactable("basement", cleaned, "inspect", valid_actions, interactables)
        return "basement"

    #Counters invalid inputs
    else:
        print(f"Invalid input '{command}' in the Basement.")
        print("Enter an interactable (", ", ".join(interactables.keys()), ") or type 'leave' to exit.")
        return "basement"


#Runs quick tests when the file is ran
if __name__ == "__main__":
    kitchen(house_state, "oven")       #Fails because power is off
    kitchen(house_state, "leave")

    basement(house_state, "toolbox")   #Fails because there is no key
    basement(house_state, "fuse box")  #Restores power
    basement(house_state, "leave")

    kitchen(house_state, "oven")       #Successfully turns on
    kitchen(house_state, "cabinet")    #Obtains toolbox key
    kitchen(house_state, "cabinet")    #Does not give a duplicate key
    kitchen(house_state, "leave")

    basement(house_state, "toolbox")   #Successfully opens
    basement(house_state, "fuse box")  #Cuts power and shuts off oven

    print("\nPower:", house_state["power_on"])
    print("Oven:", house_state["oven_on"])
    print("Inventory:", house_state["inventory"])
    #Output should be: Power: False\n, Oven: False\n, Inventory: ['toolbox key']


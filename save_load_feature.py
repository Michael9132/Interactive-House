"""
File Name: save_load.py
Author: Michael Ferguson
Version: 12-11-2026
Section: F26
Description: Save and load the player's actions.
"""

#Require JSON and OS to convert dictions and lists into text while also checking if a save file already exists
import json
import os
#Name of save file
DEFAULT_SAVE_FILE = "house_save.json"

#Saves the clean user input
def clean_text(text):
    return text.strip().lower()

#Saves the current room, inventory, and room state to the JSON file
def save_progress(current_room, inventory, room_states=None, filename=DEFAULT_SAVE_FILE):
    if room_states is None:
        room_states = {}
    #Bundles all the information into one dictionary saved together
    save_data = {
        "current_room": clean_text(current_room),
        "inventory": list(inventory),
        "room_states": room_states,
    }
    #Uses write mode to write the formatted JSON data
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(save_data, file, indent=2)
        print(f"Progress saved to '{filename}'.")
        return True
    #Catches errors
    except OSError as error:
        print(f"Could not save progress to '{filename}': {error}")
        return False

#Loads the progress from the JSON file, and it handles missing or invalid files
def load_progress(filename=DEFAULT_SAVE_FILE, fallback_room="entryway"):
    if not os.path.exists(filename):
        print(f"No save file found at '{filename}'. Starting fresh in '{fallback_room}'.")
        return fallback_room, [], {}
    #Opens the save file in read mode
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
    #Handles JSON files that have errors
    except (OSError, json.JSONDecodeError) as error:
        print(f"Could not load '{filename}' ({error}). Starting fresh in '{fallback_room}'.")
        return fallback_room, [], {}

    if not isinstance(data, dict):
        print("Save file format is invalid. Starting fresh.")
        return fallback_room, [], {}
    #Safely pulls the saved values
    saved_room = data.get("current_room", fallback_room)
    saved_inventory = data.get("inventory", [])
    saved_states = data.get("room_states", {})
    #Verifys if the loaded inventory and room_states are valid
    if not isinstance(saved_inventory, list):
        saved_inventory = []
    if not isinstance(saved_states, dict):
        saved_states = {}
    #Confirms and restores the room state
    print(f"Loaded progress from '{filename}'. Current room: {saved_room}")
    return saved_room, saved_inventory, saved_states

#Handles save and load commands if if/elif/else functions
def handle_save_load_command(command, current_room, inventory, room_states=None, filename=DEFAULT_SAVE_FILE):
    cleaned = clean_text(command)

    if cleaned == "save":
        save_progress(current_room, inventory, room_states, filename)
        return current_room, inventory, room_states
    elif cleaned == "load":
        loaded_room, loaded_inv, loaded_states = load_progress(filename)
        return loaded_room, loaded_inv, loaded_states
    else:
        print(f"Unknown save/load command '{command}'. Try 'save' or 'load'.")
        return current_room, inventory, room_states

#Runs a test to ensure it works
if __name__ == "__main__":
    test_room = "living room"
    test_inv = ["spare house key", "flashlight"]
    test_states = {"living room": {"lamp_on": True}}
    #Saves the test data to a JSON file
    save_progress(test_room, test_inv, test_states)
    #Loads the data and prints the state
    restored_room, restored_inv, restored_states = load_progress()
    print("Restored room:", restored_room)
    print("Restored inventory:", restored_inv)
    print("Restored states:", restored_states)

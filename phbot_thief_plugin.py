# PHBot Plugin: Auto Leave Party & Equip Job Item on Profile Change
# Save as: auto_job_switch.py in Plugins folder
# This plugin adds a setting to select which job item to equip.

from phBot import *
import phBot
import QtBind
import json
import os

# Plugin name and version
pName = "AutoJobSwitcher"
pVersion = "1.0"

# Paths
path = os.path.join(get_config_dir(), pName)
if not os.path.exists(path):
    os.makedirs(path)
config_file = os.path.join(path, "config.json")

# UI
gui = QtBind.init(pName, pName)
QtBind.createLabel(gui, "Select Job Type:", 20, 10)
combo_job_type = QtBind.createCombobox(gui, 20, 30, 150, 22)
QtBind.append(gui, combo_job_type, "Thief")
QtBind.append(gui, combo_job_type, "Hunter")
QtBind.append(gui, combo_job_type, "Trader")

QtBind.createLabel(gui, "Job item name to equip:", 20, 60)
input_job_item = QtBind.createLineEdit(gui, "", 20, 80, 200, 20)
QtBind.createButton(gui, "save_config", "Save", 230, 78)
gui = QtBind.init(pName, pName)
QtBind.createLabel(gui, "Job item name to equip on profile change:", 20, 20)
input_job_item = QtBind.createLineEdit(gui, "", 20, 40, 200, 20)
QtBind.createButton(gui, "save_config", "Save", 230, 38)

# Load config
config = {"job_type": "Thief", "job_item": ""}

def load_config():
    global config
    if os.path.exists(config_file):
        with open(config_file, "r") as f:
            config = json.load(f)
            QtBind.setText(gui, input_job_item, config.get("job_item", ""))
            QtBind.setCurrentIndex(gui, combo_job_type, ["Thief","Hunter","Trader"].index(config.get("job_type","Thief")))("job_item", ""))
    else:
        config = {"job_item": ""}

# Save config
def save_config():
    config["job_type"] = QtBind.text(gui, combo_job_type)
    config["job_item"]] = QtBind.text(gui, input_job_item)
    with open(config_file, "w") as f:
        json.dump(config, f)
    log("[AutoJobSwitcher] Settings saved.")

# Trigger: Profile changed
# Equip based on selected job type
def profile_loaded(profileName):
    if not config.get("job_item"):
        log("[AutoJobSwitcher] No job item set.")
        return

    # Leave party
    log("[AutoJobSwitcher] Leaving party...")
    phBot.leave_party()

    # Equip job item
    item_name = config.get("job_item")
    bag = get_inventory()["items"]

    for slot, item in enumerate(bag):
        if item and item.get("name", "") == item_name:
            log(f"[AutoJobSwitcher] Equipping job item: {item_name}")
            phBot.equip_item(slot)
            return

    log(f"[AutoJobSwitcher] Job item not found in inventory: {item_name}")

# Load config on start
load_config()

log(f"Plugin {pName} v{pVersion} loaded successfully.")

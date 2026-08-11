import json
import random
import subprocess
import os

class InfiniteCraftSave:
    def __init__(self, filename):
        with open(filename, 'r') as f:
            self.content = json.loads(f.read())

    def change_name(self, new_name):
        self.content["name"] = new_name

    def add_item(self, name, emoji="💧", id=None):
        if id == None:
            id = random.randint(100, 999999)
        self.content["items"].append(
            {
                "id": id,
                "text": name,
                "emoji": emoji
            }
        )

    def remove_item(self, name):
        for item in self.content["items"]:
            if item["text"] == name:
                index = self.content["items"].index(item)
                del self.content["items"][index]

    def add_screen_item(self, coords, id=None):
        x, y = coords
        if id == None:
            id = random.randint(100, 999999)
        self.content["instances"].append({
            "itemId": id,
            "x": x,
            "y": y
        })

    def save_to(self, filename):
        with open(filename, 'w') as f:
            json.dump(self.content, f, indent=0, ensure_ascii=False)

    def save_and_compress_to(self, filename):
        with open(filename, 'w') as f:
            json.dump(self.content, f, indent=0, ensure_ascii=False)

        # Infinite craft uses gzip, so we too
        subprocess.run(["gzip", "-k", filename])
        os.remove(filename)

        gzip_file = filename + ".gz"
        subprocess.run(["mv", gzip_file, filename])

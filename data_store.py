import pyxel
import json
import os

class DataStore:
    def __init__(self):
        self.dir = pyxel.user_data_dir('bruhder', "claw_game")
        self.data = {}
        
        if not os.path.exists(self.dir):
            os.makedirs(self.dir)
            print('New Data')
        
        if os.path.exists(self.dir):
            with open(self.dir, 'r') as f:
                self.data = json.load(f)
                print("Load Data")
                print(self.data)
        else:
            os.makedirs(self.dir)
            print('New Data')
        
    def save(self, key: str, value: any):
        self.data[key] = value
        with open(self.dir, 'w') as f:
            json.dump(self.data, f, indent=4)
    
    
        
        
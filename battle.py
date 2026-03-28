class Battler():
    def __init__(self):
        self.name = ""
        self.type = ""

class Battle():
    def __init__(self):
        self.attacker = Battler
        self.defender = Battler
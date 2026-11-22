
from src.ports.animatronic import AnimatronicBehaviour
from src.domain.enums import Location
from src.domain.schemas import Animatronic
import random 

class FNAF1Behaviour(AnimatronicBehaviour):

    def __init__(self, animatronic : Animatronic):
        self.animatronic = animatronic
        self.stage = 0
        self.current_position
    
    @property
    def is_near_office(self):
        return self.current_position in {Location.L_DOOR, Location.R_DOOR}
    
    def jumpscare(self):
        pass
        
    def movement_opportunity(self):
        # dice roll, 1-20, number <= ai_level result in movement
        dice_roll = random.randint(1,20)
        if dice_roll > 20 or dice_roll < 1:
            return False
        
        return dice_roll <= self.animatronic.ai_level
    
    def update_position(self,):
        
        
    def update_ai(self, modifier: int):
        # update animatronics ai based on modifier
        self.ai_level += modifier

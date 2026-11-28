
from src.ports.animatronic import AnimatronicBehaviour
from src.domain.enums import Location
from src.domain.constants import ANIMATRONIC_PATH
from src.domain.schemas import Animatronic
import random 
import time

door_closed = False
class FNAF1Behaviour(AnimatronicBehaviour):
    
    def __init__(self, animatronic : Animatronic):
        self.animatronic = animatronic
        self.next_movement_at = time.monotonic() + self.animatronic.opportunity_interval
    
    @property
    def is_near_office(self)->bool:
        return self.animatronic.current_position in {Location.L_DOOR, Location.R_DOOR}
    
    def jumpscare(self)->bool:
        print(f"[{self.animatronic.name}] {self.animatronic.name} JUMPSCARE!!!")
        
    def movement_opportunity(self):
        # dice roll, 1-20, number <= ai_level result in movement
        dice_roll = random.randint(1,20)

        print(f"[DICE] {self.animatronic.name} rolled {dice_roll}")
        return dice_roll <= self.animatronic.ai_level
    
    def _move(self):
        # get next possible room 
        path = self.animatronic.allowed_paths
        allowed_room = path.get(self.animatronic.current_position)
        
        if not allowed_room:
            return self.animatronic.current_position
        
        return random.choice(allowed_room)
        
    def update(self)->bool:
        now = time.monotonic()
        
        #if not time to move, then return false
        if now < self.next_movement_at:
            return False
        
        # time to move
        self.next_movement_at = now + self.animatronic.opportunity_interval
        
        can_move = self.movement_opportunity()
        
        if not can_move:
             print(f"[Position] {self.animatronic.name} Stay in place {self.animatronic.current_position.value}")
             return False 
        
        # if outside the office
        if self.is_near_office:
            if door_closed:
                self.animatronic.current_position = Location.CAM_1B
                return False
            self.jumpscare()
            return True 

        #calculate next position
        next_position = self._move()
        print(f"[Position] {self.animatronic.name} moves from {self.animatronic.current_position.value} -> {next_position.value}")
        self.animatronic.current_position = next_position
        return False
    
    def update_ai(self, modifier: int):
        # update animatronics ai based on modifier
        self.ai_level += modifier

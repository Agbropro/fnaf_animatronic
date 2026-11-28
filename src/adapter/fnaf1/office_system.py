from src.ports.office import OfficeInterface
from src.domain.schemas import DoorState
from src.domain.enums import Location
import time 

class FNAF1Office(OfficeInterface):

    def __init__(self):
        self.l_door: DoorState = self._init_door(location=Location.L_DOOR)
        self.r_door: DoorState = self._init_door(location=Location.R_DOOR)
    
    def _init_door(self, location: Location):
        return DoorState(
            name= location,
            door_closed= False,
            lights_on= False,
            lights_timer= 2.0,
            light_started_at= 0.0,
        )
        
    def turn_light_on(self, door: DoorState):
        door.lights_on = True
        door.light_started_at = time.monotonic()
    
    def update_light(self, door: DoorState):
        if door.lights_on:
            elapsed = time.monotonic() - door.light_started_at
            if elapsed >= door.lights_timer:
                door.lights_on = False
    def lights(self,door: DoorState, state: bool=True):
        
        if not state:
            pass
        else:
            self.turn_light_on(door)
        
        self.update_light()
        
        # start = time.monotonic()
        # door.lights_on = state
        # while door.lights_on:
        #     elapsed = time.monotonic() - start
            
        #     if elapsed >= door.lights_timer:
        #         door.lights_on = False
                
    def door_system(self):
        return super().door_system()

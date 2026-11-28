from src.domain.constants import ANIMATRONIC_PATH
from src.domain.schemas import Animatronic
from src.domain.enums import Location, OpportunityIntervals
from src.adapter.fnaf1.animatronic_behaviour import FNAF1Behaviour
import random
import time

chica = Animatronic(
    id = 2,
    name="CHICA",   
    current_position= Location.CAM_1A,
    opportunity_interval= OpportunityIntervals.CHICA.value,
    timer = 0.0,
    stall_timer= 0.0,
    ai_level= 5,
    stage=0,
    allowed_paths= ANIMATRONIC_PATH.get("CHICA")
)
bonnie = Animatronic(
    id = 2,
    name="BONNIE",   
    current_position= Location.CAM_1A,
    opportunity_interval= OpportunityIntervals.BONNIE.value,
    timer = 0.0,
    stall_timer= 0.0,
    ai_level= 5,
    stage=0,
    allowed_paths= ANIMATRONIC_PATH.get("BONNIE")
)


chica_behaviour = FNAF1Behaviour(animatronic=chica)
bonnie_behaviour = FNAF1Behaviour(animatronic=bonnie)
behaviours = chica_behaviour,bonnie_behaviour
night_running = True
start = time.monotonic()

while night_running:
    for behaviour in behaviours:
        attacked = behaviour.update()

        if attacked:
            night_running = False
            break 
    time.sleep(0.05)

print(f"Ended in {round(time.monotonic()-start,5)}")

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
    opportunity_interval= 1.0, #OpportunityIntervals.CHICA.value,
    timer = 0.0,
    stall_timer= 0.0,
    ai_level= 5,
    stage=0,
    allowed_paths= ANIMATRONIC_PATH.get("CHICA")
)

chica_behaviour = FNAF1Behaviour(animatronic=chica)

chica_behaviour.update_position()

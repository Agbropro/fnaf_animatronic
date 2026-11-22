from dataclasses import dataclass
from src.domain.enums import Cameras

@dataclass(slots=True)
class Animatronic:
    id:                     int
    name:                   str
    current_position:       int
    opportunity_interval:   float
    ai_level:               int
    stage:                  int #for foxy
    cam_open_failure:            bool # for freddy and foxy
    allowed_paths:          dict[str,list[str]]
    
    
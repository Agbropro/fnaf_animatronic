from dataclasses import dataclass, field
from src.domain.enums import Location

@dataclass(slots=True)
class Animatronic:
    id:                     int
    name:                   str
    current_position:       str
    
    opportunity_interval:   float
    timer:                  float
    stall_timer:            float
    
    ai_level:               int
    stage:                  int #for foxy
    allowed_paths: dict[Location, list[Location]] = field(default_factory=dict)
    
    
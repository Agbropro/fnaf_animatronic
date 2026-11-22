from enum import Enum,StrEnum

class Location(StrEnum):
    # Office / Doors
    L_DOOR = "Left Door"
    R_DOOR = "Right Door"
    OFFICE = "Office"

    # Cameras
    CAM_1A = "Show stage"
    CAM_1B = "Dining area"
    CAM_1C = "Pirate cove"
    CAM_2A = "West hall"
    CAM_2B = "W. hall corner"
    CAM_3  = "Supply closet"
    CAM_4A = "East hall"
    CAM_4B = "E. hall corner"
    CAM_5  = "Backstage"
    CAM_6  = "Kitchen"
    CAM_7  = "Restrooms"

class DoorState(Enum):
    OPEN    =   0
    CLOSED  =   1
    
class OpportunityIntervals(Enum):
    FREDDY  =   3.02
    BONNIE  =   4.97
    CHICA   =   4.98
    FOXY    =   5.01
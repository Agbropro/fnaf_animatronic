from src.domain.enums import Location

#Graph of animatronics path

ANIMATRONIC_PATH = { 
            "BONNIE":{
                Location.CAM_1A: [Location.CAM_1B, Location.CAM_5],     # From Show Stage -> Dining Area or Backstage
                Location.CAM_1B: [Location.CAM_5, Location.CAM_2A],     # From Dining Area -> Backstage or West Hall
                Location.CAM_5:  [Location.CAM_1B, Location.CAM_2A],    # From Backstage -> Dining Area or West Hall
                Location.CAM_2A: [Location.CAM_3, Location.CAM_2B],     # From West Hall -> Supply Closet or W. Hall Corner
                Location.CAM_3:  [Location.CAM_2A,Location.L_DOOR],     # From Supply Closet -> West Hall or Left Door
                Location.CAM_2B: [Location.CAM_3, Location.L_DOOR],     # From W. Hall Corner -> Supply Closet or Left Door,
                Location.L_DOOR: [Location.OFFICE],                      # Enter Office if door not close upon successfull movement opportunity
            },
            "CHICA":{
                    Location.CAM_1A:     [Location.CAM_1B],                     # Show Stage -> Dining Area (100%)
                    Location.CAM_1B:     [Location.CAM_7, Location.CAM_6],      # Dining Area -> Restrooms OR Kitchen
                    Location.CAM_7:      [Location.CAM_6, Location.CAM_4A],     # Restrooms -> Kitchen OR East Hall
                    Location.CAM_6:      [Location.CAM_7, Location.CAM_4A],     # Kitchen -> Restrooms OR East Hall
                    Location.CAM_4A:     [Location.CAM_1B, Location.CAM_4B],    # East Hall -> Dining Area OR E. Hall Corner
                    Location.CAM_4B:     [Location.CAM_4A, Location.R_DOOR],    # E. Hall Corner -> East Hall OR Right Door
                    Location.R_DOOR:     [Location.OFFICE]                      # Enter Office if door not close upon successfull movement opportunity
            },
            "FREDDY":{
                Location.CAM_1A: [Location.CAM_1B], # Note: Only leaves 1A after Bonnie & Chica have left
                Location.CAM_1B: [Location.CAM_7],
                Location.CAM_7:  [Location.CAM_6],
                Location.CAM_6:  [Location.CAM_4A],
                Location.CAM_4A: [Location.CAM_4B],
                Location.CAM_4B: [Location.R_DOOR], # Attacks directly from 4B if Right Door is open
            }
        }

# BONNIE_PATH = {
#     Location.CAM_1A: [Location.CAM_1B, Location.CAM_5],     # From Show Stage -> Dining Area or Backstage
#     Location.CAM_1B: [Location.CAM_5, Location.CAM_2A],     # From Dining Area -> Backstage or West Hall
#     Location.CAM_5:  [Location.CAM_1B, Location.CAM_2A],    # From Backstage -> Dining Area or West Hall
#     Location.CAM_2A: [Location.CAM_3, Location.CAM_2B],     # From West Hall -> Supply Closet or W. Hall Corner
#     Location.CAM_3:  [Location.CAM_2A,Location.L_DOOR], # From Supply Closet -> West Hall or Left Door
#     Location.CAM_2B: [Location.CAM_3, Location.L_DOOR],  # From W. Hall Corner -> Supply Closet or Left Door
# }

# CHICA_PATH = {
#     Location.CAM_1A:     [Location.CAM_1B],                     # Show Stage -> Dining Area (100%)
#     Location.CAM_1B:     [Location.CAM_7, Location.CAM_6],      # Dining Area -> Restrooms OR Kitchen
#     Location.CAM_7:      [Location.CAM_6, Location.CAM_4A],     # Restrooms -> Kitchen OR East Hall
#     Location.CAM_6:      [Location.CAM_7, Location.CAM_4A],     # Kitchen -> Restrooms OR East Hall
#     Location.CAM_4A:     [Location.CAM_1B, Location.CAM_4B],    # East Hall -> Dining Area OR E. Hall Corner
#     Location.CAM_4B:     [Location.CAM_4A, Location.R_DOOR],# E. Hall Corner -> East Hall OR Right Door
# }

# FREDDY_PATH = {
#     Location.CAM_1A: [Location.CAM_1B], # Note: Only leaves 1A after Bonnie & Chica have left
#     Location.CAM_1B: [Location.CAM_7],
#     Location.CAM_7:  [Location.CAM_6],
#     Location.CAM_6:  [Location.CAM_4A],
#     Location.CAM_4A: [Location.CAM_4B],
#     Location.CAM_4B: [Location.R_DOOR], # Attacks directly from 4B if Right Door is open
# }

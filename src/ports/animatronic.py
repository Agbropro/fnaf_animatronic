from abc import ABC, abstractmethod
from domain.enums import Cameras

class AnimatronicBehaviour(ABC):
    
    @abstractmethod
    def jumpscare(self):
        ...
     
    @abstractmethod   
    def movement_opportunity(self):
        ...
        
    @abstractmethod
    def update_position(self,allowed_paths: list[Cameras]):
        ...
        
    @abstractmethod
    def update_ai(self, modifier):
        pass
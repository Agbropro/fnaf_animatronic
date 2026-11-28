from abc import ABC, abstractmethod
from src.domain.enums import Location

class AnimatronicBehaviour(ABC):
    
    @abstractmethod
    def jumpscare(self):
        ...
     
    @abstractmethod   
    def movement_opportunity(self):
        ...
        
    @abstractmethod
    def update_position(self,allowed_paths: list[Location]):
        ...
        
    @abstractmethod
    def update_ai(self, modifier):
        pass
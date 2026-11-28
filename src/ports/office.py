from abc import ABC, abstractmethod
from src.domain.enums import Location

class OfficeInterface(ABC):
    
    @abstractmethod
    def lights(self):
        ...
    
    @abstractmethod
    def door_system(self):
        ...
from abc import ABC, abstractmethod
from src.domain.enums import Location

class OfficeInterface(ABC):
    
    @abstractmethod
    def flashlight(location: Location):
        ...
    
    @abstractmethod
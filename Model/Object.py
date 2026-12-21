from abc import ABC, abstractmethod

class Object(ABC):
    def __init__(self, id):
        self.id = id 

    @abstractmethod
    def step(self, dtime):
        pass

    @property
    def get_id(self):
        return self.id
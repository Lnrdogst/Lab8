from datetime import datetime
from .publisher import DinnerPublisher

class RestaurantService:
    def __init__(self, publisher=None):
        self.publisher = publisher or DinnerPublisher()
        
    def register_dinner(self, amount: float, card_number: str, restaurant_code: str) -> dict:
        """
        Registrar Cena y Publicar Evento de Transacción.
        """
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")
            
        event = {
            "amount": amount,
            "card_number": card_number,
            "restaurant_code": restaurant_code,
            "timestamp": datetime.now().isoformat()
        }
        
        self.publisher.publish(event)
        return event

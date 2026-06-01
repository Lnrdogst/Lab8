import sys
import os
from dotenv import load_dotenv
from restaurant.service import RestaurantService

load_dotenv()

def main():
    service = RestaurantService()
    
    # Datos de prueba
    amount = 150.00
    card_number = "1234-5678-9012-3456"
    restaurant_code = "REST-001"
    
    print(f"Registrando cena en {restaurant_code} por ${amount}...")
    event = service.register_dinner(amount, card_number, restaurant_code)
    print("¡Cena registrada y evento publicado exitosamente!")
    print(f"Evento enviado: {event}")

if __name__ == "__main__":
    main()

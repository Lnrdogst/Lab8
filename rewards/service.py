class RewardsService:
    def __init__(self):
        # Base de datos en memoria para el ejercicio
        self.accounts = {}

    def calculate_points(self, amount: float) -> int:
        """
        Calcular Puntos/Recompensas.
        Regla: 1 punto por cada unidad monetaria gastada.
        """
        return int(amount)
        
    def update_account(self, card_number: str, points: int) -> int:
        """
        Actualizar Cuenta del Cliente.
        """
        if card_number not in self.accounts:
            self.accounts[card_number] = 0
        self.accounts[card_number] += points
        return self.accounts[card_number]
        
    def send_notification(self, card_number: str, points_earned: int, total_points: int):
        """
        Enviar Notificación (Email/SMS).
        Simulado mediante un print.
        """
        print(f"Notificación: Cliente con tarjeta {card_number} ha ganado {points_earned} puntos. Total: {total_points}.")
        
    def process_dinner_event(self, amount: float, card_number: str) -> int:
        """
        Flujo completo: calcular, actualizar y notificar.
        """
        points = self.calculate_points(amount)
        total_points = self.update_account(card_number, points)
        self.send_notification(card_number, points, total_points)
        return total_points

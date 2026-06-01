import pika
import json
from .service import RewardsService

class RewardsConsumer:
    def __init__(self, host='localhost', queue='dinner_events', service=None):
        self.host = host
        self.queue = queue
        self.service = service or RewardsService()

    def callback(self, ch, method, properties, body):
        """
        Recibir y Procesar Mensaje.
        """
        try:
            event = json.loads(body)
            print(f"Recibido evento: {event}")
            self.service.process_dinner_event(event['amount'], event['card_number'])
        except Exception as e:
            print(f"Error procesando mensaje: {e}")

    def start_consuming(self):
        connection = pika.BlockingConnection(pika.ConnectionParameters(self.host))
        channel = connection.channel()
        channel.queue_declare(queue=self.queue)
        
        channel.basic_consume(
            queue=self.queue,
            on_message_callback=self.callback,
            auto_ack=True
        )
        
        print(f"Esperando mensajes en la cola {self.queue}...")
        channel.start_consuming()

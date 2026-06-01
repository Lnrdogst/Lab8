import pika
import json

class DinnerPublisher:
    def __init__(self, host='localhost', queue='dinner_events'):
        self.host = host
        self.queue = queue

    def publish(self, message: dict):
        connection = pika.BlockingConnection(pika.ConnectionParameters(self.host))
        channel = connection.channel()
        channel.queue_declare(queue=self.queue)
        
        channel.basic_publish(
            exchange='',
            routing_key=self.queue,
            body=json.dumps(message)
        )
        connection.close()

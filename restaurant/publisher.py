import pika
import json
import os

class DinnerPublisher:
    def __init__(self, host=None, queue='dinner_events', user=None, password=None):
        self.host = host or os.getenv('RABBITMQ_HOST', 'localhost')
        self.user = user or os.getenv('RABBITMQ_USER', 'guest')
        self.password = password or os.getenv('RABBITMQ_PASS', 'guest')
        self.queue = queue

    def publish(self, message: dict):
        credentials = pika.PlainCredentials(self.user, self.password)
        parameters = pika.ConnectionParameters(self.host, credentials=credentials)
        connection = pika.BlockingConnection(parameters)
        channel = connection.channel()
        channel.queue_declare(queue=self.queue)
        
        channel.basic_publish(
            exchange='',
            routing_key=self.queue,
            body=json.dumps(message)
        )
        connection.close()

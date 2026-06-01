import os
from dotenv import load_dotenv
from rewards.consumer import RewardsConsumer

load_dotenv()

def main():
    consumer = RewardsConsumer()
    try:
        consumer.start_consuming()
    except KeyboardInterrupt:
        print("\nConsumidor detenido.")

if __name__ == "__main__":
    main()

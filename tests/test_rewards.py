import pytest
import json
from unittest.mock import MagicMock
from rewards.service import RewardsService
from rewards.consumer import RewardsConsumer

def test_calculate_points():
    service = RewardsService()
    assert service.calculate_points(150.5) == 150

def test_update_account():
    service = RewardsService()
    service.update_account("CARD-1", 100)
    assert service.accounts["CARD-1"] == 100
    
    service.update_account("CARD-1", 50)
    assert service.accounts["CARD-1"] == 150

def test_process_dinner_event(capsys):
    service = RewardsService()
    total = service.process_dinner_event(200.0, "CARD-2")
    
    assert total == 200
    assert service.accounts["CARD-2"] == 200
    
    # Verificar notificación
    captured = capsys.readouterr()
    assert "CARD-2" in captured.out
    assert "200 puntos" in captured.out

def test_consumer_callback(mocker):
    mock_service = MagicMock()
    consumer = RewardsConsumer(service=mock_service)
    
    body = json.dumps({"amount": 120.0, "card_number": "CARD-3"}).encode('utf-8')
    consumer.callback(None, None, None, body)
    
    mock_service.process_dinner_event.assert_called_once_with(120.0, "CARD-3")

def test_consumer_callback_invalid_json(mocker, capsys):
    mock_service = MagicMock()
    consumer = RewardsConsumer(service=mock_service)
    
    consumer.callback(None, None, None, b"invalid json")
    
    captured = capsys.readouterr()
    assert "Error procesando mensaje" in captured.out
    mock_service.process_dinner_event.assert_not_called()

def test_consumer_start_consuming(mocker):
    mock_pika = mocker.patch("rewards.consumer.pika")
    
    consumer = RewardsConsumer()
    consumer.start_consuming()
    
    mock_pika.BlockingConnection.assert_called_once()
    mock_connection = mock_pika.BlockingConnection.return_value
    mock_channel = mock_connection.channel.return_value
    
    mock_channel.queue_declare.assert_called_once_with(queue='dinner_events')
    mock_channel.basic_consume.assert_called_once()
    mock_channel.start_consuming.assert_called_once()

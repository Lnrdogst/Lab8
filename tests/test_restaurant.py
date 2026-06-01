import pytest
from unittest.mock import MagicMock
from restaurant.service import RestaurantService
from restaurant.publisher import DinnerPublisher

def test_register_dinner_valid():
    mock_publisher = MagicMock()
    service = RestaurantService(publisher=mock_publisher)
    
    event = service.register_dinner(100.0, "1234-5678", "REST-01")
    
    assert event["amount"] == 100.0
    assert event["card_number"] == "1234-5678"
    assert "timestamp" in event
    mock_publisher.publish.assert_called_once_with(event)

def test_register_dinner_invalid_amount():
    mock_publisher = MagicMock()
    service = RestaurantService(publisher=mock_publisher)
    
    with pytest.raises(ValueError, match="Amount must be greater than zero"):
        service.register_dinner(0, "1234-5678", "REST-01")

def test_publisher_publish(mocker):
    # Mocking pika.BlockingConnection
    mock_pika = mocker.patch("restaurant.publisher.pika")
    
    publisher = DinnerPublisher()
    publisher.publish({"test": "data"})
    
    mock_pika.BlockingConnection.assert_called_once()
    mock_connection = mock_pika.BlockingConnection.return_value
    mock_channel = mock_connection.channel.return_value
    
    mock_channel.queue_declare.assert_called_once_with(queue='dinner_events')
    mock_channel.basic_publish.assert_called_once()
    mock_connection.close.assert_called_once()

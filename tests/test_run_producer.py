import pytest
from unittest.mock import patch
from run_producer import main

@patch('run_producer.RestaurantService')
def test_run_producer_main(mock_service_class, capsys):
    mock_service_instance = mock_service_class.return_value
    mock_service_instance.register_dinner.return_value = {"mock": "event"}
    
    main()
    
    mock_service_instance.register_dinner.assert_called_once_with(150.00, "1234-5678-9012-3456", "REST-001")
    captured = capsys.readouterr()
    assert "¡Cena registrada" in captured.out

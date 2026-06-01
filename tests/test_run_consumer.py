import pytest
from unittest.mock import patch
from run_consumer import main

@patch('run_consumer.RewardsConsumer')
def test_run_consumer_main(mock_consumer_class):
    mock_consumer_instance = mock_consumer_class.return_value
    main()
    mock_consumer_instance.start_consuming.assert_called_once()

@patch('run_consumer.RewardsConsumer')
def test_run_consumer_main_keyboard_interrupt(mock_consumer_class, capsys):
    mock_consumer_instance = mock_consumer_class.return_value
    mock_consumer_instance.start_consuming.side_effect = KeyboardInterrupt()
    
    main()
    
    captured = capsys.readouterr()
    assert "Consumidor detenido." in captured.out

import pytest
from app.calculator_config import Config

def test_config_default_history_file(monkeypatch):
    # Ensure the environment variable is completely cleared out for the test
    monkeypatch.delenv("HISTORY_FILE", raising=False)
    config = Config()
    assert config.history_file == "history.csv"

def test_config_custom_history_file(monkeypatch):
    # Simulate an environment where the .env file has a custom path
    monkeypatch.setenv("HISTORY_FILE", "custom_test_history.csv")
    config = Config()
    assert config.history_file == "custom_test_history.csv"
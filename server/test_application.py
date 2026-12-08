"""Unit tests for server application."""

from server.application import TestMe

def test_take_five():
    """Verify take_five returns 5."""
    assert TestMe().take_five() == 5

def test_port():
    """Verify default port is 8000."""
    assert TestMe().port() == 8000

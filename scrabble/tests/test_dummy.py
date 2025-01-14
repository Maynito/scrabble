"""A test case for the dummy module."""

import pytest
from scrabble.dummy import dummy_function

def test_dummy_function():
    """Test the dummy function."""
    assert dummy_function() == 42


# test_daoarenacore.py
"""
Tests for DAOArenaCore module.
"""

import unittest
from daoarenacore import DAOArenaCore

class TestDAOArenaCore(unittest.TestCase):
    """Test cases for DAOArenaCore class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = DAOArenaCore()
        self.assertIsInstance(instance, DAOArenaCore)
        
    def test_run_method(self):
        """Test the run method."""
        instance = DAOArenaCore()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

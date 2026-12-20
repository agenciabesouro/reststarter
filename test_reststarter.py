# test_reststarter.py
"""
Tests for reststarter module.
"""

import unittest
from reststarter import reststarter

class Testreststarter(unittest.TestCase):
    """Test cases for reststarter class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = reststarter()
        self.assertIsInstance(instance, reststarter)
        
    def test_run_method(self):
        """Test the run method."""
        instance = reststarter()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

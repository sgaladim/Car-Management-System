"""
Pytest tests for validation functions.
"""
import pytest
from datetime import datetime
from app.validators import validate_car_year, validate_price, validate_manufacturer_name, validate_manufacturer_founded_year
from app.db import HAS_MANUFACTURER_FK

class TestValidateCarYear:
    """Test validate_car_year function."""
    
    def test_valid_year_1886(self):
        """Test minimum valid year (1886 - first automobile)."""
        ok, msg = validate_car_year(1886)
        assert ok is True
        assert msg == ""
    
    def test_valid_year_current_plus_one(self):
        """Test maximum valid year (current_year + 1)."""
        current_year = datetime.now().year
        ok, msg = validate_car_year(current_year + 1)
        assert ok is True
        assert msg == ""
    
    def test_valid_year_middle(self):
        """Test a valid year in the middle of the range."""
        ok, msg = validate_car_year(2020)
        assert ok is True
        assert msg == ""
    
    def test_invalid_year_too_low(self):
        """Test year below minimum (1885)."""
        ok, msg = validate_car_year(1885)
        assert ok is False
        assert "1886" in msg
    
    def test_invalid_year_too_high(self):
        """Test year above maximum (current_year + 2)."""
        current_year = datetime.now().year
        ok, msg = validate_car_year(current_year + 2)
        assert ok is False
        assert str(current_year + 1) in msg
    
    def test_invalid_year_none(self):
        """Test None value."""
        ok, msg = validate_car_year(None)
        assert ok is False
        assert "required" in msg.lower()
    
    def test_invalid_year_string(self):
        """Test invalid string value."""
        ok, msg = validate_car_year("not a number")
        assert ok is False
        assert "valid number" in msg.lower()

class TestValidatePrice:
    """Test validate_price function."""
    
    def test_valid_price_zero(self):
        """Test minimum valid price (0)."""
        ok, msg = validate_price(0)
        assert ok is True
        assert msg == ""
    
    def test_valid_price_max(self):
        """Test maximum valid price (1,000,000)."""
        ok, msg = validate_price(1_000_000)
        assert ok is True
        assert msg == ""
    
    def test_valid_price_middle(self):
        """Test a valid price in the middle."""
        ok, msg = validate_price(25000.50)
        assert ok is True
        assert msg == ""
    
    def test_invalid_price_negative(self):
        """Test negative price."""
        ok, msg = validate_price(-100)
        assert ok is False
        assert "negative" in msg.lower()
    
    def test_invalid_price_too_high(self):
        """Test price above maximum."""
        ok, msg = validate_price(1_000_001)
        assert ok is False
        assert "1,000,000" in msg or "1000000" in msg
    
    def test_invalid_price_none(self):
        """Test None value."""
        ok, msg = validate_price(None)
        assert ok is False
        assert "required" in msg.lower()
    
    def test_invalid_price_string(self):
        """Test invalid string value."""
        ok, msg = validate_price("not a number")
        assert ok is False
        assert "valid number" in msg.lower()

class TestValidateCarYearEdgeCases:
    """Test edge cases for validate_car_year."""
    
    def test_edge_case_1886(self):
        """Edge case: exactly 1886."""
        ok, msg = validate_car_year(1886)
        assert ok is True
    
    def test_edge_case_1885(self):
        """Edge case: one below minimum."""
        ok, msg = validate_car_year(1885)
        assert ok is False
    
    def test_edge_case_current_year_plus_one(self):
        """Edge case: current year + 1."""
        current_year = datetime.now().year
        ok, msg = validate_car_year(current_year + 1)
        assert ok is True
    
    def test_edge_case_current_year_plus_two(self):
        """Edge case: current year + 2 (invalid)."""
        current_year = datetime.now().year
        ok, msg = validate_car_year(current_year + 2)
        assert ok is False

